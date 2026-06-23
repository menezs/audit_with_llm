import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Settings:
    api_key: Optional[str]
    llm_model: str = "google/gemma-4-e4b"
    temperature: float = 0.0
    provider: str = "openai"
    base_url: Optional[str] = None
    verbose: bool = False
    max_retries: int = 3
    retry_delay: float = 2.0

    @classmethod
    def from_env(cls) -> "Settings":
        api_key = os.getenv("OPENAI_API_KEY")
        provider = os.getenv("LLM_PROVIDER", "openai")
        base_url = os.getenv("LLM_BASE_URL")
        llm_model = os.getenv("LLM_MODEL", "google/gemma-4-e4b")
        verbose = os.getenv("LLM_VERBOSE", "false").lower() in ("true", "1", "yes")
        max_retries = int(os.getenv("LLM_MAX_RETRIES", "3"))
        retry_delay = float(os.getenv("LLM_RETRY_DELAY", "2.0"))

        if not api_key and provider != "ollama" and not base_url:
            raise ValueError("OPENAI_API_KEY environment variable not set (or use LLM_PROVIDER=ollama / set LLM_BASE_URL)")

        return cls(
            api_key=api_key,
            provider=provider,
            base_url=base_url,
            llm_model=llm_model,
            verbose=verbose,
            max_retries=max_retries,
            retry_delay=retry_delay,
        )
