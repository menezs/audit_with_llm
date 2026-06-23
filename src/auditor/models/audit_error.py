from dataclasses import dataclass


@dataclass
class AuditError:
    chunk_index: int
    chunk_text: str
    doc_path: str
    error_type: str
    error_message: str
    timestamp: str

    def to_dict(self) -> dict:
        return {
            "chunk_index": self.chunk_index,
            "chunk_text": self.chunk_text,
            "doc_path": self.doc_path,
            "error_type": self.error_type,
            "error_message": self.error_message,
            "timestamp": self.timestamp,
        }
