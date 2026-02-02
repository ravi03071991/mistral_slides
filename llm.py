import os
import json
from mistralai import Mistral

SYSTEM_PROMPT = """You are a presentation designer. Given a design document, create a structured presentation.

Output a JSON array of slides. Each slide must have a "layout" field and content fields based on the layout type.

Available layouts:
1. "title" - Opening slide. Fields: title (string), subtitle (string, optional)
2. "bullets" - Content with bullet points. Fields: title (string), bullets (array of strings, max 5)
3. "two_column" - Comparison or grouped content. Fields: title (string), left (array), right (array)
4. "big_number" - Highlight a key metric. Fields: number (string), description (string)
5. "section" - Section divider. Fields: title (string)
6. "quote" - Notable quote. Fields: quote (string), attribution (string, optional)

Guidelines:
- Start with a "title" slide
- Use "section" slides to separate major topics
- Keep bullet points concise (< 15 words each)
- Use "big_number" for impressive statistics
- Use "two_column" for comparisons (pros/cons, before/after, options)
- Create 6-12 slides typically
- Focus on key points, not every detail

Output ONLY valid JSON, no markdown or explanation."""

EXAMPLE_OUTPUT = """[
  {"layout": "title", "title": "Project Alpha", "subtitle": "Technical Design Overview"},
  {"layout": "section", "title": "Problem Statement"},
  {"layout": "bullets", "title": "Current Challenges", "bullets": ["Manual process takes 4 hours", "High error rate of 15%", "No audit trail"]},
  {"layout": "big_number", "number": "4hrs", "description": "Time spent on manual data entry per day"},
  {"layout": "section", "title": "Proposed Solution"},
  {"layout": "two_column", "title": "Architecture", "left": ["Frontend: React", "API: FastAPI"], "right": ["Database: PostgreSQL", "Cache: Redis"]},
  {"layout": "bullets", "title": "Key Features", "bullets": ["Automated data ingestion", "Real-time validation", "Complete audit logging"]},
  {"layout": "bullets", "title": "Next Steps", "bullets": ["Phase 1: Core API", "Phase 2: UI", "Phase 3: Integrations"]}
]"""


def generate_slides_structure(document: str, model: str = "mistral-large-latest") -> list[dict]:
    """Use Mistral to generate slide structure from a document."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))

    response = client.chat.complete(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Here's an example output format:\n{EXAMPLE_OUTPUT}"},
            {"role": "user", "content": f"Now create slides for this document:\n\n{document}"},
        ],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    result = json.loads(content)

    # Handle if LLM wraps in an object
    if isinstance(result, dict) and "slides" in result:
        return result["slides"]
    return result


def generate_slides_from_reasoning(topic: str, reasoning: str, model: str = "mistral-large-latest") -> list[dict]:
    """Generate slide structure from Magistral's reasoning output."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))

    response = client.chat.complete(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Here's an example output format:\n{EXAMPLE_OUTPUT}"},
            {
                "role": "user",
                "content": f"""Create slides for a presentation about: {topic}

Here is the structured outline and reasoning for how to organize this presentation:

{reasoning}

Follow the suggested structure and layouts from the reasoning above. Output the JSON array of slides.""",
            },
        ],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    result = json.loads(content)

    if isinstance(result, dict) and "slides" in result:
        return result["slides"]
    return result
