"""AI-powered research assistant agent using Claude 3.5 Sonnet.

This module implements the entry point for an autonomous research agent that uses
tool-augmented language models (TALM) to answer user queries. The agent decides
which tools to invoke (web search, Wikipedia, file persistence) based on the
user's research query and synthesizes findings into a structured response.

The workflow:
  1. User enters a research query via CLI prompt
  2. Agent receives the query along with available tools and system instructions
  3. Claude autonomously selects and executes appropriate tools
  4. Agent synthesizes tool outputs into a ResearchResponse object
  5. Structured response is validated and displayed to the user

Environment:
  Requires ANTHROPIC_API_KEY to be set (loaded via python-dotenv).
"""

from typing import cast
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import BaseMessage
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.tools import BaseTool
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage
from langgraph.graph.state import CompiledStateGraph
from tools import search_tool, wiki_tool, save_tool
from responses import ResearchResponse

load_dotenv()


# Claude 3.5 Sonnet LLM instance configured for tool-augmented reasoning.
# Used as the core decision-maker that orchestrates tool selection and execution.
llm: ChatAnthropic = ChatAnthropic(model="claude-3-5-sonnet-20241022")

# Pydantic output parser that validates agent responses against the ResearchResponse
# schema. Ensures structured, type-safe outputs with consistent field presence.
parser: PydanticOutputParser[ResearchResponse] = PydanticOutputParser(
    pydantic_object=ResearchResponse
)

# System prompt that defines the agent's role and expected output format.
# Instructs Claude to act as a research assistant and format responses as JSON
# matching the ResearchResponse schema. The parser automatically injects format
# instructions into this template.
system_prompt: str = """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text:
{format_instructions}
""".format(format_instructions=parser.get_format_instructions())

# List of tools available to the agent for autonomous tool selection.
# The agent can invoke any combination of these tools based on query context:
#   - search_tool: Web search via DuckDuckGo for current/recent information
#   - wiki_tool: Knowledge base lookups via Wikipedia for structured facts
#   - save_tool: Persistence layer for saving research results to text files
tools: list[BaseTool] = [search_tool, wiki_tool, save_tool]

# Compiled agent graph with tools and system prompt configured.
# Acts as the orchestrator that receives user queries and manages tool execution.
agent: CompiledStateGraph = create_agent(
    model=llm, tools=tools, system_prompt=system_prompt
)

# User-provided research query obtained via CLI prompt.
query: str = input("What can i help you research? ")

# Agent execution result containing the conversation history and all messages.
# The structure is a dict with a "messages" key containing the message thread.
response: dict[str, list[BaseMessage]] = agent.invoke(
    {"messages": [HumanMessage(content=query)]}
)

try:
    # Extract the last message from the agent response.
    last_message: BaseMessage = response["messages"][-1]

    # Validate that the response is an AI-generated message (not a tool or system message).
    if isinstance(last_message, AIMessage):
        # Extract the message content as a string.
        output_text: str | list[str | dict] = last_message.content
        # Parse and validate the response against the ResearchResponse schema.
        structured_response: ResearchResponse = parser.parse(cast(str, output_text))
        print(structured_response)
    else:
        print("No response generated")
except Exception as e:
    # Fallback error handling: display raw response for debugging.
    print("Error parsing response", e)
    print("Raw Response -", response)
