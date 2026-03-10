"""LLM provider configuration."""

import os

# Supported providers
PROVIDERS = {
    "mistral": {
        "name": "Mistral AI",
        "env_key": "MISTRAL_API_KEY",
        "models": [
            "mistral-large-latest",
            "mistral-medium-latest",
            "mistral-small-latest",
            "magistral-medium-latest",
        ],
        "default_model": "mistral-large-latest",
        "reasoning_model": "magistral-medium-latest",
        "has_ocr": True,
    },
    "sarvam": {
        "name": "Sarvam AI",
        "env_key": "SARVAM_API_KEY",
        "models": [
            "sarvam-m",
            "sarvam-30b",
            "sarvam-30b-16k",
            "sarvam-105b",
            "sarvam-105b-32k",
        ],
        "default_model": "sarvam-30b",
        "reasoning_model": "sarvam-30b",
        "has_ocr": True,
    },
}


def get_provider_name() -> str:
    """Get the configured LLM provider from env. Defaults to mistral."""
    return os.environ.get("LLM_PROVIDER", "mistral").lower()


def get_available_providers() -> list[dict]:
    """Return list of providers that have API keys configured."""
    available = []
    for key, config in PROVIDERS.items():
        has_key = bool(os.environ.get(config["env_key"]))
        available.append({
            "id": key,
            "name": config["name"],
            "available": has_key,
            "models": config["models"],
            "default_model": config["default_model"],
        })
    return available
