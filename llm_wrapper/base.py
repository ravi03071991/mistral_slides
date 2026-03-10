"""Abstract base class for LLM providers."""

from abc import ABC, abstractmethod


class LLMClient(ABC):
    """Unified interface for LLM providers."""

    @abstractmethod
    def chat_complete(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        """Send a chat completion request and return the text response."""
        ...

    @abstractmethod
    def chat_complete_json(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        """Send a chat completion request expecting JSON output. Returns raw JSON string."""
        ...

    @abstractmethod
    def get_default_model(self) -> str:
        """Return the default model for this provider."""
        ...

    @abstractmethod
    def get_reasoning_model(self) -> str:
        """Return the reasoning/planning model for this provider."""
        ...

    def has_ocr(self) -> bool:
        """Whether this provider supports OCR."""
        return False

    def has_web_search(self) -> bool:
        """Whether this provider supports web search agents."""
        return False
