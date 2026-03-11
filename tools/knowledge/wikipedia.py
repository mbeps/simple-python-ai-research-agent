"""Wikipedia query tool."""

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


api_wrapper: WikipediaAPIWrapper = WikipediaAPIWrapper(
    top_k_results=1, doc_content_chars_max=100
)
wiki_tool: WikipediaQueryRun = WikipediaQueryRun(api_wrapper=api_wrapper)
