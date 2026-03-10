#!/usr/bin/env python3
"""Generate PowerPoint presentations from design documents using AI."""

import argparse
import sys
from pathlib import Path

from pptx import Presentation

from layouts import (
    add_title_slide,
    add_bullets_slide,
    add_two_column_slide,
    add_big_number_slide,
    add_section_slide,
    add_quote_slide,
)
from themes import (
    THEMES,
    THEME_LAYOUT_FUNCTIONS,
    get_available_themes,
)
from llm import generate_slides_structure, generate_slides_from_reasoning
from research import research_topic, reason_presentation_structure


def render_slide(prs: Presentation, slide_data: dict, theme_name: str = None) -> None:
    """Render a single slide based on its layout type."""
    layout = slide_data.get("layout", "bullets")

    if theme_name and theme_name in THEMES:
        # Use themed layouts
        if layout == "title":
            THEME_LAYOUT_FUNCTIONS["title"](prs, slide_data["title"], slide_data.get("subtitle", ""), theme_name)
        elif layout == "bullets":
            THEME_LAYOUT_FUNCTIONS["bullets"](prs, slide_data["title"], slide_data.get("bullets", []), theme_name)
        elif layout == "two_column":
            THEME_LAYOUT_FUNCTIONS["two_column"](prs, slide_data["title"], slide_data.get("left", []), slide_data.get("right", []), theme_name)
        elif layout == "big_number":
            THEME_LAYOUT_FUNCTIONS["big_number"](prs, slide_data["number"], slide_data.get("description", ""), theme_name)
        elif layout == "section":
            THEME_LAYOUT_FUNCTIONS["section"](prs, slide_data["title"], theme_name)
        elif layout == "quote":
            THEME_LAYOUT_FUNCTIONS["quote"](prs, slide_data["quote"], slide_data.get("attribution", ""), theme_name)
        else:
            print(f"Warning: Unknown layout '{layout}', skipping slide")
    else:
        # Use default custom layouts
        if layout == "title":
            add_title_slide(prs, slide_data["title"], slide_data.get("subtitle", ""))
        elif layout == "bullets":
            add_bullets_slide(prs, slide_data["title"], slide_data.get("bullets", []))
        elif layout == "two_column":
            add_two_column_slide(prs, slide_data["title"], slide_data.get("left", []), slide_data.get("right", []))
        elif layout == "big_number":
            add_big_number_slide(prs, slide_data["number"], slide_data.get("description", ""))
        elif layout == "section":
            add_section_slide(prs, slide_data["title"])
        elif layout == "quote":
            add_quote_slide(prs, slide_data["quote"], slide_data.get("attribution", ""))
        else:
            print(f"Warning: Unknown layout '{layout}', skipping slide")


def render_presentation(slides_data: list[dict], output_path: str, theme_name: str = None) -> str:
    """Render slides to a PPTX file."""
    print(f"Rendering {len(slides_data)} slides...")

    if theme_name and theme_name in THEMES:
        print(f"Using theme: {THEMES[theme_name]['name']}")

    prs = Presentation()
    prs.slide_width = 9144000  # 10 inches
    prs.slide_height = 5143500  # 5.625 inches (16:9)

    for slide_data in slides_data:
        render_slide(prs, slide_data, theme_name)

    prs.save(output_path)
    print(f"Saved: {output_path}")
    return output_path


def generate_from_document(document: str, output_path: str, model: str = None, theme: str = None, provider: str = None) -> str:
    """Generate a presentation from a document."""
    print("Analyzing document with AI...")
    slides_data = generate_slides_structure(document, model=model, provider=provider)
    return render_presentation(slides_data, output_path, theme)


def generate_from_topic(topic: str, output_path: str, theme: str = None, provider: str = None) -> str:
    """Generate a presentation from a topic using web search and reasoning."""
    print(f"Researching: {topic}")
    research = research_topic(topic)

    print("Planning presentation structure...")
    reasoning = reason_presentation_structure(topic, research, provider=provider)

    print("Generating slides...")
    slides_data = generate_slides_from_reasoning(topic, reasoning, provider=provider)

    return render_presentation(slides_data, output_path, theme)


def list_themes():
    """Print available themes."""
    print("Available themes:")
    for name, config in THEMES.items():
        gradient = "✓" if config.get("gradient") else " "
        print(f"  - {name:20} | {config['name']:20} | Gradient: {gradient}")


def main():
    parser = argparse.ArgumentParser(description="Generate presentations from documents or topics")
    parser.add_argument("input", nargs="?", help="Input document path (markdown, txt, etc.)")
    parser.add_argument("-o", "--output", help="Output PPTX path", default="presentation.pptx")
    parser.add_argument("--topic", help="Generate from topic using web search + reasoning")
    parser.add_argument("--theme", help="Theme to use (modern_dark, ocean_gradient, minimal_light, sunset_warm)")
    parser.add_argument("--list-themes", action="store_true", help="List available themes")
    parser.add_argument("--model", help="Model to use for document mode")
    parser.add_argument("--provider", help="LLM provider (mistral, sarvam)", default=None)

    args = parser.parse_args()

    if args.list_themes:
        list_themes()
        sys.exit(0)

    if args.topic:
        generate_from_topic(args.topic, args.output, args.theme, provider=args.provider)
    elif args.input:
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"Error: {args.input} not found")
            sys.exit(1)
        document = input_path.read_text()
        generate_from_document(document, args.output, args.model, args.theme, provider=args.provider)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
