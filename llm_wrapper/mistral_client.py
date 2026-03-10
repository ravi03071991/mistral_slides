"""Mistral AI LLM client implementation."""

import os
from mistralai import Mistral
from .base import LLMClient


class MistralClient(LLMClient):
    """Mistral AI provider."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.environ.get("MISTRAL_API_KEY")
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY is required")
        self._client = Mistral(api_key=self.api_key)

    def chat_complete(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        model = model or self.get_default_model()
        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
        }
        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        response = self._client.chat.complete(**kwargs)
        return response.choices[0].message.content

    def chat_complete_json(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        model = model or self.get_default_model()
        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "response_format": {"type": "json_object"},
        }
        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        response = self._client.chat.complete(**kwargs)
        return response.choices[0].message.content

    def get_default_model(self) -> str:
        return "mistral-large-latest"

    def get_reasoning_model(self) -> str:
        return "magistral-medium-latest"

    def has_ocr(self) -> bool:
        return True

    def has_web_search(self) -> bool:
        return True

    # --- Mistral-specific features ---

    def ocr_process(self, file_content_b64: str) -> list[str]:
        """Use Mistral OCR to extract text from a document."""
        response = self._client.ocr.process(
            model="mistral-ocr-latest",
            document={
                "type": "base64",
                "data": file_content_b64,
            },
        )
        return [page.markdown for page in response.pages]
