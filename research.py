"""Web search and reasoning pipeline for topic-based slide generation."""

import os
from tavily import TavilyClient
from llm_wrapper import get_client


def research_topic(topic: str) -> str:
    """Search the web for information about a topic using Tavily.

    Tavily is a provider-agnostic search API optimized for LLM applications.
    Requires TAVILY_API_KEY environment variable.
    """
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY is required for web research")

    client = TavilyClient(api_key=api_key)

    response = client.search(
        query=topic,
        search_depth="advanced",
        max_results=10,
        include_answer="advanced",
    )

    # Build a comprehensive research summary
    parts = []

    # Include Tavily's AI-generated answer if available
    if response.get("answer"):
        parts.append(f"## Summary\n{response['answer']}")

    # Include individual search results
    if response.get("results"):
        parts.append("## Sources")
        for result in response["results"]:
            title = result.get("title", "Untitled")
            content = result.get("content", "")
            url = result.get("url", "")
            parts.append(f"### {title}\n{content}\n(Source: {url})")

    result = "\n\n".join(parts)

    # Trim to avoid overloading LLM context for reasoning step
    max_chars = 8000
    if len(result) > max_chars:
        result = result[:max_chars] + "\n\n[Research truncated for brevity...]"

    return result


def reason_presentation_structure(topic: str, research: str, provider: str = None) -> str:
    """Use a reasoning model to plan how to structure the presentation."""
    client = get_client(provider)
    model = client.get_reasoning_model()

    messages = [
        {
            "role": "system",
            "content": "You are an expert presentation designer. Think deeply about how to structure content into an engaging, well-organized presentation.",
        },
        {
            "role": "user",
            "content": f"""I need to create a presentation about: {topic}

Here is the research I gathered:

{research}

Think through the following:
1. What is the best narrative arc for this presentation? (hook -> context -> main content -> conclusion)
2. What are the 5-8 key points that MUST be included?
3. How should the slides be organized for maximum impact and logical flow?
4. Which statistics or numbers would make impressive "big number" highlight slides?
5. What comparisons or groupings would work well as two-column layouts?
6. What would be a compelling opening slide title and subtitle?

Provide your reasoning and then output a structured outline with:
- Suggested slide titles
- Key content for each slide
- Recommended layout type for each (title, bullets, two_column, big_number, section, quote)""",
        },
    ]

    return client.chat_complete(messages, model=model)
