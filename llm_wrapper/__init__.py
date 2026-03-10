"""LLM wrapper package - unified interface for multiple LLM providers."""

from .base import LLMClient
from .config import get_provider_name, get_available_providers, PROVIDERS
from .mistral_client import MistralClient
from .sarvam_client import SarvamClient


def get_client(provider: str | None = None) -> LLMClient:
    """Get an LLM client for the specified provider.

    Args:
        provider: Provider name ("mistral" or "sarvam"). Defaults to LLM_PROVIDER env var.

    Returns:
        An LLMClient instance for the specified provider.
    """
    provider = provider or get_provider_name()

    if provider == "mistral":
        return MistralClient()
    elif provider == "sarvam":
        return SarvamClient()
    else:
        raise ValueError(f"Unknown provider: {provider}. Supported: {list(PROVIDERS.keys())}")


__all__ = [
    "LLMClient",
    "get_client",
    "get_provider_name",
    "get_available_providers",
    "MistralClient",
    "SarvamClient",
]
