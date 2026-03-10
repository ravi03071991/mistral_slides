"""FastAPI backend for slide generator."""

import os
import sys
import subprocess
import tempfile
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(Path(__file__).parent.parent / ".env")

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from typing import List
from llm import generate_slides_structure, generate_slides_from_reasoning
from research import research_topic, reason_presentation_structure
from generator import render_presentation
from themes import THEMES
from ocr import extract_text_from_files
from llm_wrapper import get_available_providers

app = FastAPI(title="SlidesForAll API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TopicRequest(BaseModel):
    topic: str
    provider: str | None = None


class Slide(BaseModel):
    layout: str
    title: str | None = None
    subtitle: str | None = None
    bullets: list[str] | None = None
    left: list[str] | None = None
    right: list[str] | None = None
    number: str | None = None
    description: str | None = None
    quote: str | None = None
    attribution: str | None = None


class GenerateRequest(BaseModel):
    slides: list[dict]
    theme: str = "modern_dark"


class DocOutlineRequest(BaseModel):
    provider: str | None = None


@app.get("/")
def health():
    return {"status": "ok"}


@app.get("/api/themes")
def get_themes():
    """Return available themes with their color info."""
    theme_list = []
    for key, config in THEMES.items():
        theme_list.append({
            "id": key,
            "name": config["name"],
            "bg_primary": f"rgb({config['bg_primary'][0]}, {config['bg_primary'][1]}, {config['bg_primary'][2]})",
            "accent": f"rgb({config['accent'][0]}, {config['accent'][1]}, {config['accent'][2]})",
            "gradient": config.get("gradient", False),
        })
    return {"themes": theme_list}


@app.get("/api/providers")
def get_providers():
    """Return available LLM providers and their configuration status."""
    return {"providers": get_available_providers()}


@app.post("/api/generate-outline")
async def generate_outline(request: TopicRequest):
    """Generate slide outline from a topic using web search + reasoning."""
    try:
        # Web search always uses Mistral (provider-specific feature)
        print(f"Researching topic: {request.topic}")
        research = research_topic(request.topic)

        print("Planning presentation structure...")
        reasoning = reason_presentation_structure(request.topic, research, provider=request.provider)

        print("Generating slides...")
        slides = generate_slides_from_reasoning(request.topic, reasoning, provider=request.provider)

        return {"slides": slides, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-outline-from-doc")
async def generate_outline_from_doc(file: UploadFile = File(...), provider: str | None = None):
    """Generate slide outline from an uploaded document."""
    try:
        content = await file.read()
        document = content.decode("utf-8")

        print("Analyzing document...")
        slides = generate_slides_structure(document, provider=provider)

        return {"slides": slides, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-outline-from-docs")
async def generate_outline_from_docs(files: List[UploadFile] = File(...), provider: str | None = None):
    """Generate slide outline from multiple uploaded documents using OCR."""
    try:
        file_data = []
        for file in files:
            content = await file.read()
            file_data.append((content, file.filename or "unknown"))

        print(f"Processing {len(files)} documents with OCR...")
        combined_text = extract_text_from_files(file_data, provider=provider)

        print("Generating slides from combined content...")
        slides = generate_slides_structure(combined_text, provider=provider)

        return {"slides": slides, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-pptx")
async def generate_pptx(request: GenerateRequest):
    """Generate final PPTX from slides data."""
    try:
        with tempfile.NamedTemporaryFile(suffix=".pptx", delete=False) as tmp:
            output_path = tmp.name

        render_presentation(request.slides, output_path, request.theme)

        return FileResponse(
            output_path,
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            filename="presentation.pptx",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/generate-pdf")
async def generate_pdf(request: GenerateRequest):
    """Generate PDF from slides data by converting PPTX."""
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            pptx_path = os.path.join(tmpdir, "presentation.pptx")
            render_presentation(request.slides, pptx_path, request.theme)

            result = subprocess.run(
                ["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmpdir, pptx_path],
                capture_output=True,
                text=True,
                timeout=60,
            )

            if result.returncode != 0:
                raise Exception(f"PDF conversion failed: {result.stderr}")

            pdf_path = os.path.join(tmpdir, "presentation.pdf")
            if not os.path.exists(pdf_path):
                raise Exception("PDF file was not created")

            with open(pdf_path, "rb") as f:
                pdf_content = f.read()

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(pdf_content)
            final_pdf_path = tmp.name

        return FileResponse(
            final_pdf_path,
            media_type="application/pdf",
            filename="presentation.pdf",
        )
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="PDF conversion timed out")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="LibreOffice not installed. Please install LibreOffice to enable PDF export.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
