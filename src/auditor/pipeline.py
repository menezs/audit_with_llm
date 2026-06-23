import json
import time
import traceback
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
from tqdm import tqdm

from .models.claim import Claim
from .models.verification_result import VerificationResult
from .models.audit_error import AuditError
from .core import Verifier, Scorer
from .config import Settings
from .services import LLMService
from .logger import AuditLogger


@dataclass
class AuditEntry:
    chunk_index: int
    chunk_text: str
    references: List[str]
    doc_path: str
    label: str
    justification: str
    score: float
    error: Optional[dict] = None
    timestamp: str = ""

    def to_dict(self) -> dict:
        d = {
            "chunk_index": self.chunk_index,
            "chunk_text": self.chunk_text,
            "references": self.references,
            "doc_path": self.doc_path,
            "label": self.label,
            "justification": self.justification,
            "score": self.score,
            "error": self.error,
            "timestamp": self.timestamp,
        }
        return d


@dataclass
class AuditReport:
    chunks_file: str
    documents_dir: str
    total_chunks: int
    timestamp: str = ""
    results: List[AuditEntry] = field(default_factory=list)
    errors: List[AuditError] = field(default_factory=list)

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]

    @property
    def total_supported(self) -> int:
        return sum(1 for r in self.results if r.label == "SUPPORTED")

    @property
    def total_unsupported(self) -> int:
        return sum(1 for r in self.results if r.label == "UNSUPPORTED")

    @property
    def total_contradicted(self) -> int:
        return sum(1 for r in self.results if r.label == "CONTRADICTED")

    @property
    def total_errors(self) -> int:
        return len(self.errors)

    @property
    def overall_score(self) -> float:
        valid = [r for r in self.results if r.score >= 0]
        if not valid:
            return 0.0
        return sum(r.score for r in valid) / len(valid)

    def to_dict(self) -> dict:
        return {
            "chunks_file": self.chunks_file,
            "documents_dir": self.documents_dir,
            "total_chunks": self.total_chunks,
            "timestamp": self.timestamp,
            "results": [r.to_dict() for r in self.results],
            "errors": [e.to_dict() for e in self.errors],
            "summary": {
                "total_supported": self.total_supported,
                "total_unsupported": self.total_unsupported,
                "total_contradicted": self.total_contradicted,
                "total_errors": self.total_errors,
                "overall_score": self.overall_score,
            },
        }

    def save_incremental(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path: Path) -> "AuditReport":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        report = cls(
            chunks_file=data["chunks_file"],
            documents_dir=data["documents_dir"],
            total_chunks=data["total_chunks"],
            timestamp=data.get("timestamp", ""),
        )

        for r in data.get("results", []):
            entry = AuditEntry(
                chunk_index=r["chunk_index"],
                chunk_text=r["chunk_text"],
                references=r.get("references", []),
                doc_path=r["doc_path"],
                label=r["label"],
                justification=r["justification"],
                score=r["score"],
                error=r.get("error"),
                timestamp=r.get("timestamp", ""),
            )
            report.results.append(entry)

        for e in data.get("errors", []):
            error = AuditError(
                chunk_index=e["chunk_index"],
                chunk_text=e["chunk_text"],
                doc_path=e["doc_path"],
                error_type=e["error_type"],
                error_message=e["error_message"],
                timestamp=e.get("timestamp", ""),
            )
            report.errors.append(error)

        return report


class AuditPipeline:
    def __init__(self, settings: Settings):
        self._settings = settings
        self._logger = AuditLogger(verbose=settings.verbose)
        self._llm_service = LLMService(
            api_key=settings.api_key,
            model=settings.llm_model,
            temperature=settings.temperature,
            provider=settings.provider,
            base_url=settings.base_url,
            logger=self._logger,
        )
        self._verifier = Verifier(self._llm_service, logger=self._logger)
        self._scorer = Scorer()
        self._max_retries = settings.max_retries
        self._retry_delay = settings.retry_delay

    @classmethod
    def create_from_env(cls) -> "AuditPipeline":
        settings = Settings.from_env()
        return cls(settings)

    def _now_iso(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3]

    def audit_chunk(self, chunk_text: str, document_text: str) -> tuple[str, float]:
        claim = Claim(text=chunk_text, index=0, source_answer=chunk_text)
        result = self._verifier.verify(claim, document_text)
        score = 1.0 if result.is_supported else (0.5 if result.is_unsupported else 0.0)
        return result.label.value, result.justification, score

    def _process_chunk(
        self,
        idx: int,
        chunk: dict,
        doc_path: Path,
    ) -> AuditEntry:
        chunk_text = chunk["text"]
        references = chunk.get("references", [])
        doc_text = doc_path.read_text(encoding="utf-8")

        last_error = None
        for attempt in range(1, self._max_retries + 1):
            try:
                self._logger.info(
                    f"Processando chunk {idx} (tentativa {attempt}/{self._max_retries})"
                )
                label, justification, score = self.audit_chunk(chunk_text, doc_text)
                self._logger.info(f"Chunk {idx} concluido: label={label}, score={score}")

                return AuditEntry(
                    chunk_index=idx,
                    chunk_text=chunk_text,
                    references=references,
                    doc_path=str(doc_path),
                    label=label,
                    justification=justification,
                    score=score,
                    error=None,
                    timestamp=self._now_iso(),
                )
            except Exception as e:
                last_error = e
                self._logger.warning(
                    f"Chunk {idx} falhou na tentativa {attempt}/{self._max_retries}: {type(e).__name__}: {e}"
                )
                if attempt < self._max_retries:
                    delay = self._retry_delay * (2 ** (attempt - 1))
                    self._logger.info(f"Aguardando {delay:.1f}s antes da proxima tentativa...")
                    time.sleep(delay)

        self._logger.error(f"Chunk {idx} falhou em todas as {self._max_retries} tentativas")
        error_obj = AuditError(
            chunk_index=idx,
            chunk_text=chunk_text,
            doc_path=str(doc_path),
            error_type=type(last_error).__name__,
            error_message=str(last_error),
            timestamp=self._now_iso(),
        )
        return AuditEntry(
            chunk_index=idx,
            chunk_text=chunk_text,
            references=references,
            doc_path=str(doc_path),
            label="ERROR",
            justification="",
            score=-1.0,
            error=error_obj.to_dict(),
            timestamp=self._now_iso(),
        )

    def _update_pbar(self, pbar: tqdm, report: AuditReport):
        pbar.set_postfix(
            S=report.total_supported,
            U=report.total_unsupported,
            C=report.total_contradicted,
            E=report.total_errors,
            refresh=True,
        )

    def run(
        self,
        chunks: List[dict],
        doc_paths: List[Path],
        chunks_file: str,
        documents_dir: str,
        output_path: Optional[Path] = None,
    ) -> AuditReport:
        report = AuditReport(
            chunks_file=chunks_file,
            documents_dir=documents_dir,
            total_chunks=len(chunks),
        )

        self._logger.info(f"Iniciando auditoria: {len(chunks)} chunks")

        pbar = tqdm(total=len(chunks), desc="Auditing", unit="chunk", ncols=100)
        for idx, chunk in enumerate(chunks):
            doc_path = doc_paths[idx]
            entry = self._process_chunk(idx, chunk, doc_path)

            report.results.append(entry)
            if entry.error:
                report.errors.append(
                    AuditError(
                        chunk_index=entry.chunk_index,
                        chunk_text=entry.chunk_text,
                        doc_path=entry.doc_path,
                        error_type=entry.error["error_type"],
                        error_message=entry.error["error_message"],
                        timestamp=entry.timestamp,
                    )
                )

            if output_path:
                report.save_incremental(output_path)

            self._update_pbar(pbar, report)
            pbar.update(1)
        pbar.close()

        self._logger.info(
            f"Auditoria concluida: {report.total_supported} supported, "
            f"{report.total_unsupported} unsupported, {report.total_contradicted} contradicted, "
            f"{report.total_errors} errors"
        )
        return report

    def run_retry(
        self,
        register_path: Path,
        doc_paths: List[Path],
        output_path: Path,
    ) -> AuditReport:
        existing = AuditReport.load(register_path)
        self._logger.info(f"Carregado register existente: {len(existing.results)} resultados, {len(existing.errors)} erros")

        failed_entries = [r for r in existing.results if r.error is not None]
        if not failed_entries:
            self._logger.info("Nenhum erro encontrado para retry")
            return existing

        self._logger.info(f"Reprocessando {len(failed_entries)} chunks com erro")

        report = AuditReport(
            chunks_file=existing.chunks_file,
            documents_dir=existing.documents_dir,
            total_chunks=existing.total_chunks,
            timestamp=existing.timestamp,
        )

        successful_indices = {r.chunk_index for r in existing.results if r.error is None}
        for r in existing.results:
            if r.error is None:
                report.results.append(r)

        chunks_dict = {}
        for r in existing.results:
            chunks_dict[r.chunk_index] = {"text": r.chunk_text, "references": r.references}

        pbar = tqdm(total=len(failed_entries), desc="Retrying", unit="chunk", ncols=100)
        for entry in failed_entries:
            idx = entry.chunk_index
            chunk = chunks_dict[idx]
            doc_path = doc_paths[idx]

            new_entry = self._process_chunk(idx, chunk, doc_path)
            report.results.append(new_entry)

            if new_entry.error:
                report.errors.append(
                    AuditError(
                        chunk_index=new_entry.chunk_index,
                        chunk_text=new_entry.chunk_text,
                        doc_path=new_entry.doc_path,
                        error_type=new_entry.error["error_type"],
                        error_message=new_entry.error["error_message"],
                        timestamp=new_entry.timestamp,
                    )
                )

            report.save_incremental(output_path)
            self._update_pbar(pbar, report)
            pbar.update(1)
        pbar.close()

        report.results.sort(key=lambda r: r.chunk_index)

        self._logger.info(
            f"Retry concluido: {report.total_supported} supported, "
            f"{report.total_unsupported} unsupported, {report.total_contradicted} contradicted, "
            f"{report.total_errors} errors"
        )
        return report
