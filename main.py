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


llm: ChatAnthropic = ChatAnthropic(model="claude-3-5-sonnet-20241022")
parser: PydanticOutputParser[ResearchResponse] = PydanticOutputParser(
    pydantic_object=ResearchResponse
)

system_prompt: str = """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text:
{format_instructions}
""".format(format_instructions=parser.get_format_instructions())

tools: list[BaseTool] = [search_tool, wiki_tool, save_tool]

agent: CompiledStateGraph = create_agent(
    model=llm, tools=tools, system_prompt=system_prompt
)

query: str = input("What can i help you research? ")
response: dict[str, list[BaseMessage]] = agent.invoke(
    {"messages": [HumanMessage(content=query)]}
)

try:
    last_message: BaseMessage = response["messages"][-1]

    if isinstance(last_message, AIMessage):
        output_text: str | list[str | dict] = last_message.content
        structured_response: ResearchResponse = parser.parse(cast(str, output_text))
        print(structured_response)
    else:
        print("No response generated")
except Exception as e:
    print("Error parsing response", e)
    print("Raw Response -", response)
