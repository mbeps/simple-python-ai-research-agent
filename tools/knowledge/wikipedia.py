"""Wikipedia knowledge base tool for structured information lookups.

This module provides a tool for the research agent to query Wikipedia for
structured facts, definitions, and background information. It uses the
WikipediaAPIWrapper configured with conservative output limits to ensure
responses are concise and relevant to the agent's reasoning.
"""

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


# WikipediaAPIWrapper configured to retrieve and summarize Wikipedia articles.
# Configuration:
#   - top_k_results=1: Return only the single most relevant article per query,
#     reducing redundancy and token usage.
#   - doc_content_chars_max=100: Limit extracted content to 100 characters,
#     providing summaries rather than full article text. This bounds output
#     size and helps the agent focus on key facts.
api_wrapper: WikipediaAPIWrapper = WikipediaAPIWrapper(
    top_k_results=1, doc_content_chars_max=100
)

# WikipediaQueryRun tool wrapping the configured API wrapper.
# The agent uses this tool to look up factual information, definitions,
# background context, and structured knowledge to augment research findings.
# Each query returns a concise summary from the most relevant Wikipedia article.
wiki_tool: WikipediaQueryRun = WikipediaQueryRun(api_wrapper=api_wrapper)
