"""OCR module supporting multiple providers (Mistral OCR and Sarvam Vision)."""

import base64
from pathlib import Path

from llm_wrapper import get_provider_name
from llm_wrapper.mistral_client import MistralClient
from llm_wrapper.sarvam_client import SarvamClient


def get_file_type(filename: str) -> str:
    """Determine file type from extension."""
    ext = Path(filename).suffix.lower()
    if ext in [".pdf"]:
        return "pdf"
    elif ext in [".png", ".jpg", ".jpeg", ".webp", ".gif"]:
        return "image"
    elif ext in [".md", ".txt"]:
        return "text"
    elif ext in [".doc", ".docx"]:
        return "document"
    return "unknown"


def extract_text_from_file(file_content: bytes, filename: str, provider: str = None) -> str:
    """Extract text from a file using OCR for PDFs and images."""
    file_type = get_file_type(filename)

    if file_type == "text":
        return file_content.decode("utf-8")

    if file_type in ["pdf", "image"]:
        return extract_with_ocr(file_content, filename, provider)

    if file_type == "document":
        try:
            return file_content.decode("utf-8")
        except UnicodeDecodeError:
            return extract_with_ocr(file_content, filename, provider)

    return file_content.decode("utf-8", errors="ignore")


def extract_with_ocr(file_content: bytes, filename: str, provider: str = None) -> str:
    """Extract text using the configured provider's OCR."""
    provider = provider or get_provider_name()

    if provider == "sarvam":
        client = SarvamClient()
        return client.ocr_process(file_content, filename)
    else:
        # Default to Mistral OCR
        client = MistralClient()
        base64_content = base64.standard_b64encode(file_content).decode("utf-8")
        pages = client.ocr_process(base64_content)
        return "\n\n".join(pages)


def extract_text_from_files(files: list[tuple[bytes, str]], provider: str = None) -> str:
    """Extract and combine text from multiple files."""
    all_text = []
    errors = []

    for i, (content, filename) in enumerate(files, 1):
        print(f"Processing file {i}/{len(files)}: {filename}")
        try:
            text = extract_text_from_file(content, filename, provider)
            if text.strip():
                all_text.append(f"## Document: {filename}\n\n{text}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            errors.append(f"{filename}: {e}")

    if not all_text:
        error_details = "; ".join(errors) if errors else "No text could be extracted"
        raise ValueError(f"Failed to extract text from documents: {error_details}")

    return "\n\n---\n\n".join(all_text)
