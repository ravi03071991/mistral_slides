"""OCR module using Mistral's document processing."""

import os
import base64
from pathlib import Path
from mistralai import Mistral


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


def extract_text_from_file(file_content: bytes, filename: str) -> str:
    """Extract text from a file using Mistral OCR for PDFs and images."""
    file_type = get_file_type(filename)

    if file_type == "text":
        return file_content.decode("utf-8")

    if file_type in ["pdf", "image"]:
        return extract_with_mistral_ocr(file_content, filename, file_type)

    if file_type == "document":
        # For .doc/.docx, try to decode as text (simplified)
        # In production, you'd use python-docx
        try:
            return file_content.decode("utf-8")
        except UnicodeDecodeError:
            return extract_with_mistral_ocr(file_content, filename, "pdf")

    return file_content.decode("utf-8", errors="ignore")


def extract_with_mistral_ocr(file_content: bytes, filename: str, file_type: str) -> str:
    """Use Mistral's OCR model for document text extraction."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))

    # Encode file as base64
    base64_content = base64.standard_b64encode(file_content).decode("utf-8")

    # Determine media type
    ext = Path(filename).suffix.lower()
    if file_type == "pdf":
        media_type = "application/pdf"
    elif ext == ".png":
        media_type = "image/png"
    elif ext in [".jpg", ".jpeg"]:
        media_type = "image/jpeg"
    elif ext == ".webp":
        media_type = "image/webp"
    elif ext == ".gif":
        media_type = "image/gif"
    else:
        media_type = "application/octet-stream"

    # Use Mistral OCR model
    response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "base64",
            "data": base64_content,
        }
    )

    # Combine all pages' text
    all_text = []
    for page in response.pages:
        all_text.append(page.markdown)

    return "\n\n".join(all_text)


def extract_text_from_files(files: list[tuple[bytes, str]]) -> str:
    """Extract and combine text from multiple files."""
    all_text = []

    for i, (content, filename) in enumerate(files, 1):
        print(f"Processing file {i}/{len(files)}: {filename}")
        try:
            text = extract_text_from_file(content, filename)
            all_text.append(f"## Document: {filename}\n\n{text}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            all_text.append(f"## Document: {filename}\n\n[Error extracting content: {e}]")

    return "\n\n---\n\n".join(all_text)
