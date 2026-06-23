import os
import sys
import json
import argparse
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv
from src.auditor import AuditPipeline

load_dotenv()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Auditoria de chunks contra documentos de contexto usando LLM"
    )
    parser.add_argument(
        "--chunks",
        required=True,
        help="Caminho para o arquivo JSON de chunks [{text, references}, ...]",
    )
    parser.add_argument(
        "--documents",
        required=True,
        help="Diretorio contendo os arquivos .md de contexto",
    )
    parser.add_argument(
        "--output-dir",
        default="./results",
        help="Diretorio de saida para resultados (default: ./results)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        default=False,
        help="Ativar logs detalhados de cada requisicao",
    )
    parser.add_argument(
        "--retry",
        action="store_true",
        default=False,
        help="Reprocessar apenas chunks com erro de uma execucao anterior",
    )
    parser.add_argument(
        "--max-retries",
        type=int,
        default=None,
        help="Numero maximo de tentativas por chunk (default: 3)",
    )
    return parser.parse_args()


def load_chunks(path: Path) -> list:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_counts(chunks: list, doc_files: list, chunks_path: str, documents_dir: str):
    n_chunks = len(chunks)
    n_docs = len(doc_files)
    if n_chunks != n_docs:
        print(
            f"ERRO: Quantidade de chunks ({n_chunks}) != "
            f"quantidade de documentos ({n_docs})"
        )
        print(f"  Chunks: {chunks_path}")
        print(f"  Documentos: {documents_dir}")
        sys.exit(1)


def build_output_path(output_dir: Path, chunks_stem: str) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    return output_dir / f"audit_{chunks_stem}_{timestamp}.json"


def find_latest_register(output_dir: Path, chunks_stem: str) -> Path | None:
    pattern = f"audit_{chunks_stem}_*.json"
    files = sorted(output_dir.glob(pattern), key=lambda f: f.stat().st_mtime, reverse=True)
    return files[0] if files else None


def main():
    args = parse_args()

    chunks_path = Path(args.chunks)
    documents_dir = Path(args.documents)
    output_dir = Path(args.output_dir)

    if not chunks_path.exists():
        print(f"ERRO: Arquivo de chunks nao encontrado: {chunks_path}")
        sys.exit(1)

    if not documents_dir.is_dir():
        print(f"ERRO: Diretorio de documentos nao encontrado: {documents_dir}")
        sys.exit(1)

    doc_files = sorted(documents_dir.glob("*.md"))
    output_dir.mkdir(parents=True, exist_ok=True)

    settings_overrides = {}
    if args.verbose:
        settings_overrides["verbose"] = True
    if args.max_retries is not None:
        settings_overrides["max_retries"] = args.max_retries

    if settings_overrides:
        from src.auditor.config import Settings
        settings = Settings.from_env()
        for k, v in settings_overrides.items():
            setattr(settings, k, v)
        pipeline = AuditPipeline(settings)
    else:
        pipeline = AuditPipeline.create_from_env()

    if args.retry:
        register_path = find_latest_register(output_dir, chunks_path.stem)
        if not register_path:
            print(f"ERRO: Nenhum register anterior encontrado para retry em {output_dir}")
            print(f"  Padrao procurado: audit_{chunks_path.stem}_*.json")
            sys.exit(1)

        print(f"Modo retry: lendo register de {register_path}")
        chunks = load_chunks(chunks_path)
        validate_counts(chunks, doc_files, str(chunks_path), str(documents_dir))

        output_path = build_output_path(output_dir, chunks_path.stem)
        report = pipeline.run_retry(
            register_path=register_path,
            doc_paths=doc_files,
            output_path=output_path,
        )
    else:
        chunks = load_chunks(chunks_path)
        validate_counts(chunks, doc_files, str(chunks_path), str(documents_dir))

        print(f"Chunks: {len(chunks)}")
        print(f"Documentos: {len(doc_files)}")

        output_path = build_output_path(output_dir, chunks_path.stem)
        report = pipeline.run(
            chunks=chunks,
            doc_paths=doc_files,
            chunks_file=str(chunks_path),
            documents_dir=str(documents_dir),
            output_path=output_path,
        )

    print(f"\nResultado salvo em: {output_path}")
    print(f"  Supported:     {report.total_supported}")
    print(f"  Unsupported:   {report.total_unsupported}")
    print(f"  Contradicted:  {report.total_contradicted}")
    print(f"  Errors:        {report.total_errors}")
    print(f"  Score:         {report.overall_score:.2f}")


if __name__ == "__main__":
    main()
