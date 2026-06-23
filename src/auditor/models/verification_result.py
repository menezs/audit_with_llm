from dataclasses import dataclass
from enum import Enum
from typing import List
from .claim import Claim


class VerificationLabel(Enum):
    SUPPORTED = "SUPPORTED"
    UNSUPPORTED = "UNSUPPORTED"
    CONTRADICTED = "CONTRADICTED"

    @classmethod
    def from_string(cls, value: str) -> "VerificationLabel":
        normalized = value.strip().upper()
        for label in cls:
            if label.value == normalized:
                return label
        return cls.CONTRADICTED


@dataclass
class VerificationResult:
    claim: Claim
    label: VerificationLabel
    justification: str
    passages: List[str]

    @property
    def is_supported(self) -> bool:
        return self.label == VerificationLabel.SUPPORTED

    @property
    def is_unsupported(self) -> bool:
        return self.label == VerificationLabel.UNSUPPORTED

    @property
    def is_contradicted(self) -> bool:
        return self.label == VerificationLabel.CONTRADICTED

    def __repr__(self) -> str:
        return f"VerificationResult(claim={self.claim.index}, label={self.label.value})"
