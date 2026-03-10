"""Sarvam AI LLM client implementation."""

import os
import json
import math
import tempfile
import zipfile
from pathlib import Path
from sarvamai import SarvamAI
from .base import LLMClient

SARVAM_OCR_MAX_PAGES = 10


class SarvamClient(LLMClient):
    """Sarvam AI provider."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.environ.get("SARVAM_API_KEY")
        if not self.api_key:
            raise ValueError("SARVAM_API_KEY is required")
        self._client = SarvamAI(
            api_subscription_key=self.api_key,
            timeout=300.0,
        )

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

        response = self._client.chat.completions(**kwargs)
        return response.choices[0].message.content

    def chat_complete_json(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int | None = None,
    ) -> str:
        model = model or self.get_default_model()

        # Sarvam doesn't have a native JSON mode, so we enforce it via prompt
        if messages and messages[0].get("role") == "system":
            messages = [dict(m) for m in messages]
            messages[0]["content"] = messages[0]["content"] + "\n\nYou MUST respond with valid JSON only. No markdown, no explanation, no extra text."
        else:
            json_instruction = {
                "role": "system",
                "content": "You MUST respond with valid JSON only. No markdown, no explanation, no extra text.",
            }
            messages = [json_instruction] + messages

        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
        }
        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        response = self._client.chat.completions(**kwargs)
        content = response.choices[0].message.content

        # Clean up response in case model wraps JSON in markdown
        content = content.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        # Validate it's parseable JSON
        json.loads(content)
        return content

    def get_default_model(self) -> str:
        return "sarvam-30b"

    def get_reasoning_model(self) -> str:
        return "sarvam-30b"

    # --- Sarvam-specific features ---

    def ocr_process(self, file_content: bytes, filename: str) -> str:
        """Use Sarvam Vision for document OCR.

        Sarvam Vision has a 10-page limit per job. For larger PDFs,
        we split into chunks and process each separately.
        """
        ext = Path(filename).suffix.lower()

        with tempfile.TemporaryDirectory() as tmpdir:
            input_path = os.path.join(tmpdir, filename)
            with open(input_path, "wb") as f:
                f.write(file_content)

            # For PDFs, split into chunks if needed
            if ext == ".pdf":
                chunks = self._split_pdf(input_path, tmpdir)
            else:
                chunks = [input_path]

            all_text = []
            for i, chunk_path in enumerate(chunks):
                print(f"  OCR processing chunk {i + 1}/{len(chunks)}...")
                text = self._ocr_single_file(chunk_path, tmpdir, i)
                if text:
                    all_text.append(text)

            return "\n\n".join(all_text)

    def _split_pdf(self, pdf_path: str, tmpdir: str) -> list[str]:
        """Split a PDF into chunks of SARVAM_OCR_MAX_PAGES pages each."""
        try:
            from pypdf import PdfReader, PdfWriter
        except ImportError:
            # If pypdf not available, just try the whole file
            print("  Warning: pypdf not installed, sending full PDF (may fail if >10 pages)")
            return [pdf_path]

        reader = PdfReader(pdf_path)
        total_pages = len(reader.pages)

        if total_pages <= SARVAM_OCR_MAX_PAGES:
            return [pdf_path]

        print(f"  PDF has {total_pages} pages, splitting into {math.ceil(total_pages / SARVAM_OCR_MAX_PAGES)} chunks...")
        chunks = []
        for start in range(0, total_pages, SARVAM_OCR_MAX_PAGES):
            writer = PdfWriter()
            end = min(start + SARVAM_OCR_MAX_PAGES, total_pages)
            for page_num in range(start, end):
                writer.add_page(reader.pages[page_num])

            chunk_path = os.path.join(tmpdir, f"chunk_{start}_{end}.pdf")
            with open(chunk_path, "wb") as f:
                writer.write(f)
            chunks.append(chunk_path)

        return chunks

    def _ocr_single_file(self, file_path: str, tmpdir: str, index: int = 0) -> str:
        """Run OCR on a single file using Sarvam Vision."""
        job = self._client.document_intelligence.create_job(
            language="en-IN",
            output_format="md",
        )
        job.upload_file(file_path)
        job.start()
        job.wait_until_complete()

        output_zip_path = os.path.join(tmpdir, f"output_{index}.zip")
        job.download_output(output_zip_path)

        texts = []
        with zipfile.ZipFile(output_zip_path, "r") as zf:
            for name in sorted(zf.namelist()):
                if name.endswith(".md"):
                    texts.append(zf.read(name).decode("utf-8"))

        return "\n\n".join(texts)
