# SlidesForAll

AI-powered presentation generator with multi-provider support. Create professional PowerPoint presentations from topics or documents using your choice of LLM provider — Sarvam AI, Mistral AI, and more.

## Features

- **Multi-provider LLM support**: Choose between Sarvam AI and Mistral AI for content generation
- **Topic-based generation**: Enter a topic and get a complete presentation with web research
- **Document-based generation**: Upload documents (PDF, images, text files) and generate slides
- **Web Research**: Automatically research topics using Tavily search
- **OCR**: Extract text from PDFs and images (Sarvam Vision or Mistral OCR)
- **Reasoning**: Uses reasoning models (Sarvam 30B / Magistral) for intelligent presentation structure planning
- **Multiple Themes**: 4 professional themes (Modern Dark, Minimal Light, Ocean Gradient, Sunset Warm)
- **Multiple Layouts**: 6 slide layouts (Title, Section, Bullets, Two Column, Big Number, Quote)
- **Live Preview**: See your slides before downloading
- **Edit Content**: Modify slide content before generating
- **Export Options**: Download as PPTX or PDF

## Supported Providers

| Provider | Chat / Slides | Reasoning | OCR | Web Search |
|----------|--------------|-----------|-----|------------|
| [Sarvam AI](https://sarvam.ai) | sarvam-30b | sarvam-30b | Sarvam Vision | — |
| [Mistral AI](https://mistral.ai) | mistral-large-latest | magistral-medium-latest | mistral-ocr-latest | — |
| [Tavily](https://tavily.com) | — | — | — | Web search for all providers |

## Tech Stack

### Backend
- **Python 3.11+**
- **FastAPI** — async API server
- **Sarvam AI SDK** — LLM, OCR (Sarvam Vision)
- **Mistral AI SDK** — LLM, OCR
- **Tavily** — web search for topic research
- **python-pptx** — PowerPoint generation
- **pypdf** — PDF splitting for OCR

### Frontend
- **Next.js** — React framework with App Router
- **TypeScript**
- **Tailwind CSS**

## Project Structure

```
slides-for-all/
├── api/
│   └── main.py              # FastAPI backend server
├── frontend/
│   ├── app/
│   │   ├── page.tsx          # Main page component
│   │   └── layout.tsx        # Root layout
│   ├── components/
│   │   ├── InputArea.tsx     # Input with provider selector
│   │   ├── SlideOutline.tsx  # Slide list with editing
│   │   ├── ThemeSelector.tsx # Theme picker
│   │   └── ThemePreview.tsx  # Live slide preview
│   └── lib/
│       └── api.ts            # API client functions
├── llm_wrapper/
│   ├── __init__.py           # get_client() factory
│   ├── base.py               # Abstract LLMClient interface
│   ├── config.py             # Provider registry
│   ├── sarvam_client.py      # Sarvam AI implementation
│   └── mistral_client.py     # Mistral AI implementation
├── generator.py              # PPTX rendering with python-pptx
├── layouts.py                # Slide layout functions
├── themes.py                 # Theme definitions and colors
├── llm.py                    # Slide structure generation
├── research.py               # Tavily web search + reasoning
├── ocr.py                    # Multi-provider OCR
├── pyproject.toml            # Python project config
└── README.md
```

## Setup

### Prerequisites

- [uv](https://docs.astral.sh/uv/) — Python package manager
- Node.js 18+
- At least one LLM provider API key (Mistral AI or Sarvam AI)
- Tavily API key (for topic-based generation with web search)
- LibreOffice (optional, for PDF export)

### Environment Variables

Create a `.env` file in the root directory:

```bash
# LLM Providers (at least one required)
SARVAM_API_KEY=your_sarvam_api_key
MISTRAL_API_KEY=your_mistral_api_key

# Web Search (required for topic-based generation)
TAVILY_API_KEY=your_tavily_api_key

# Default provider (optional, defaults to sarvam)
LLM_PROVIDER=sarvam
```

### Backend

```bash
uv sync
uv run uvicorn api.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The app will be available at http://localhost:3000

## Usage

### Generate from Topic

1. Select your AI provider from the dropdown
2. Enter a topic (e.g., "Indian Space Program ISRO")
3. Click the arrow button to submit
4. Wait for web research and slide generation
5. Review and edit slides
6. Select a theme
7. Download as PPTX or PDF

### Generate from Documents

1. Select your AI provider
2. Click the + button to upload documents (PDF, images, .md, .txt, .docx)
3. Click the arrow button to submit
4. OCR extracts text, then slides are generated
5. Review, edit, and download

## Themes

| Theme | Description |
|-------|-------------|
| Modern Dark | Dark background with orange accent |
| Minimal Light | Clean white background with teal accent |
| Ocean Gradient | Blue gradient background with cyan accent |
| Sunset Warm | Dark purple with warm orange accent |

## Architecture

```
User Input → Tavily Web Search → Reasoning Model → Slide Generation → PPTX Rendering
                                      ↑                    ↑
                              Sarvam / Magistral    Sarvam / Mistral
```

The `llm_wrapper` package provides a unified interface across providers. Web search (Tavily) and OCR are provider-aware but use provider-specific implementations under the hood.

## Credits

Built with [Sarvam AI](https://sarvam.ai), [Mistral AI](https://mistral.ai), and [Tavily](https://tavily.com).
