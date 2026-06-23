from typing import Optional
from ..models.claim import Claim
from ..models.verification_result import VerificationLabel, VerificationResult
from ..services.llm_service import LLMService
from ..logger import AuditLogger


class Verifier:
    def __init__(
        self,
        llm_service: LLMService,
        system_message: Optional[str] = None,
        logger: Optional[AuditLogger] = None,
    ):
        self._llm = llm_service
        self._system_message = system_message or "You are an expert fact-checker."
        self._logger = logger or AuditLogger()

    def verify(self, claim: Claim, document_text: str) -> VerificationResult:
        prompt = self._build_prompt(claim.text, document_text)

        self._logger.debug(f"Verificando claim index={claim.index}, text={claim.text[:80]}...")
        data = self._llm.complete_json(prompt, self._system_message)

        label = VerificationLabel.from_string(data.get("label", "CONTRADICTED"))
        justification = data.get("justification", "")
        self._logger.debug(f"Verificacao concluida: label={label.value}")

        return VerificationResult(
            claim=claim,
            label=label,
            justification=justification,
            passages=[document_text],
        )

    def _build_prompt(self, claim: str, document_text: str) -> str:
        return f"""
You are a strict evidence-grounded verification system.

Your task is to classify the relationship between the CLAIM and the PROVIDED EVIDENCE.

You **MUST** evaluate the claim using **ONLY** the provided evidence.
You MUST completely ignore:
- prior conversation context
- chat history
- world knowledge
- assumptions
- common sense not explicitly supported by the evidence
- information outside the evidence block

Claim:
\"\"\"
{claim}
\"\"\"

Evidence:
\"\"\"
{document_text}
\"\"\"

Definitions:

- SUPPORTED:
  The claim is explicitly stated or can be directly inferred ONLY from the provided evidence.

- UNSUPPORTED:
  The evidence does not contain enough information to verify the claim.
  This includes cases where:
  - the claim may be true in reality, but is not grounded in the evidence
  - the evidence is incomplete, vague, or insufficient
  - verification would require external knowledge or assumptions

- CONTRADICTED:
  The evidence explicitly conflicts with or disproves the claim.

Critical Rules:
- Treat the evidence as the ONLY source of truth
- Never use external knowledge
- Never use information from previous messages or conversation history
- Never infer missing facts unless they are directly supported by the evidence
- If the evidence is ambiguous or incomplete, return UNSUPPORTED
- Prefer UNSUPPORTED over SUPPORTED when uncertain
- Only classify as CONTRADICTED when the evidence clearly conflicts with the claim

Instructions:
- Respond ONLY with valid JSON
- Do not include markdown
- Do not include explanations outside the JSON
- The JSON must contain exactly these fields:
  - "label"
  - "justification"

Output format:
{{
  "label": "SUPPORTED | UNSUPPORTED | CONTRADICTED",
  "justification": "brief evidence-grounded explanation"
}}
"""
