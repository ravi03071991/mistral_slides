# SlidesForAll

AI-powered presentation generator with multi-provider support. Create professional PowerPoint presentations from topics or documents using Mistral AI, Sarvam AI, and Tavily Search.

<p align="center">
  <img src="frontend/public/mistral_logo.png" alt="SlidesForAll" width="120">
</p>

## Features

- **Topic-based generation**: Enter a topic and get a complete presentation with web research
- **Document-based generation**: Upload documents (PDF, images, text files) and generate slides
- **Multi-provider support**: Choose between Mistral AI and Sarvam AI for content generation
- **Web Research**: Automatically research topics using Tavily search
- **OCR**: Extract text from PDFs and images using Mistral's Pixtral model
- **Magistral Reasoning**: Uses Magistral model for intelligent presentation structure planning
- **Multiple Themes**: Choose from 4 professional themes (Modern Dark, Minimal Light, Ocean Gradient, Sunset Warm)
- **Multiple Layouts**: 6 slide layouts (Title, Section, Bullets, Two Column, Big Number, Quote)
- **Live Preview**: See your slides before downloading
- **Edit Content**: Modify slide content before generating
- **Export Options**: Download as PPTX or PDF

## Tech Stack

### Backend
- **Python 3.11+**
- **FastAPI** - High-performance async API
- **Mistral AI SDK** - LLM integration, OCR
- **Sarvam AI SDK** - Alternative LLM provider
- **Tavily** - Web search for topic research
- **python-pptx** - PowerPoint generation

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling

## Project Structure

```
slides-for-all/
├── api/
│   └── main.py          # FastAPI backend server
├── frontend/
│   ├── app/
│   │   ├── page.tsx     # Main page component
│   │   └── layout.tsx   # Root layout
│   ├── components/
│   │   ├── InputArea.tsx      # Input with LeChat-style UI
│   │   ├── SlideOutline.tsx   # Slide list with editing
│   │   ├── ThemeSelector.tsx  # Theme picker
│   │   └── ThemePreview.tsx   # Live slide preview
│   ├── lib/
│   │   └── api.ts       # API client functions
│   └── public/
│       └── mistral_logo.png
├── generator.py         # PPTX generation with python-pptx
├── layouts.py           # Slide layout rendering functions
├── themes.py            # Theme definitions and colors
├── llm.py               # Mistral AI LLM integration
├── llm_wrapper.py       # Multi-provider LLM abstraction
├── research.py          # Web search (Tavily) + Magistral reasoning
├── ocr.py               # Mistral OCR for documents
├── pyproject.toml       # Python project configuration
└── README.md
```

## Setup

## Environment Variables

Create a `.env` file in the root directory:

```bash
MISTRAL_API_KEY=your_mistral_api_key_here
SARVAM_API_KEY=your_sarvam_api_key_here    # optional
TAVILY_API_KEY=your_tavily_api_key_here     # optional, for web search
```

### Prerequisites

- [uv](https://docs.astral.sh/uv/) - Python package manager
- Node.js 18+
- At least one provider API key (Mistral AI or Sarvam AI)
- LibreOffice (optional, for PDF export)

### Backend Setup

```bash
# Install dependencies
uv sync

# Start backend server
uv run uvicorn api.main:app --reload --port 8000
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The app will be available at http://localhost:3001

## Usage

### Generate from Topic

1. Enter a topic in the input field (e.g., "History of artificial intelligence")
2. Select your preferred AI provider from the dropdown
3. Click the arrow button to submit
4. Wait for web research and slide generation
5. Review and edit slides as needed
6. Select a theme
7. Download as PPTX or PDF

### Generate from Documents

1. Click the + button to upload documents
2. Select one or more files (PDF, images, .md, .txt, .docx)
3. Click the arrow button to submit
4. OCR will extract text from documents
5. Review, edit, and download

## Themes

| Theme | Description |
|-------|-------------|
| Modern Dark | Dark background with orange accent |
| Minimal Light | Clean white background with blue accent |
| Ocean Gradient | Blue gradient background |
| Sunset Warm | Warm coral/salmon colors |

## Credits

Built with:
- [Mistral AI](https://mistral.ai) - LLM content generation, OCR, and reasoning (Magistral)
- [Sarvam AI](https://sarvam.ai) - Alternative LLM provider
- [Tavily](https://tavily.com) - Web search for topic research
