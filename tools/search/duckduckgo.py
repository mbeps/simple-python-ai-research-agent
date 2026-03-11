"""DuckDuckGo web search tool for querying current information.

This module provides a tool for the research agent to perform web searches
using the DuckDuckGo search engine. It enables the agent to discover recent,
real-time information from across the web to answer user queries.
"""

from langchain_community.tools import DuckDuckGoSearchRun


# DuckDuckGoSearchRun tool for full-text web searches.
# The agent uses this tool to find current and recent information, articles,
# and web results relevant to the research query. Results include snippets
# with URLs that are returned to the agent for synthesis into the research
# summary. Operates without requiring an API key.
search_tool: DuckDuckGoSearchRun = DuckDuckGoSearchRun()
