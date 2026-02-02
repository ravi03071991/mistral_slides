"""Web search and reasoning pipeline for topic-based slide generation."""

import os
from mistralai import Mistral


def research_topic(topic: str) -> str:
    """Use Agents API with web search to gather information about a topic."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))

    # Create a web search agent
    agent = client.beta.agents.create(
        model="mistral-medium-2505",
        name="Research Agent",
        description="Agent for researching topics using web search",
        instructions="You are a research assistant. Search the web to find comprehensive, accurate information about topics. Synthesize the information into a clear summary.",
        tools=[{"type": "web_search"}],
    )

    # Start conversation with the agent
    response = client.beta.conversations.start(
        agent_id=agent.id,
        inputs=f"""Research this topic thoroughly: {topic}

Find and synthesize:
- Key facts and background information
- Important dates and timeline
- Notable figures, numbers, and statistics
- Recent developments and news
- Different perspectives or aspects of the topic

Provide a comprehensive research summary.""",
    )

    # Extract the research content from response
    result = ""
    for output in response.outputs:
        if hasattr(output, "content"):
            content = output.content
            if isinstance(content, list):
                for item in content:
                    if hasattr(item, "text"):
                        result += item.text
                    elif isinstance(item, str):
                        result += item
            elif isinstance(content, str):
                result += content

    return result


def reason_presentation_structure(topic: str, research: str, model: str = "magistral-medium-latest") -> str:
    """Use Magistral to reason about how to structure the presentation."""
    client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY"))

    response = client.chat.complete(
        model=model,
        messages=[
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
1. What is the best narrative arc for this presentation? (hook → context → main content → conclusion)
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
        ],
    )

    return response.choices[0].message.content
