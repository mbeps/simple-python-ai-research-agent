from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage
from tools import search_tool, wiki_tool, save_tool
from responses import ResearchResponse

load_dotenv()


llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

system_prompt: str = """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text:
{format_instructions}
""".format(format_instructions=parser.get_format_instructions())

tools = [search_tool, wiki_tool, save_tool]

agent = create_agent(model=llm, tools=tools, system_prompt=system_prompt)

query = input("What can i help you research? ")
response = agent.invoke({"messages": [HumanMessage(content=query)]})

try:
    last_message = response["messages"][-1]

    if isinstance(last_message, AIMessage):
        output_text = last_message.content
        structured_response = parser.parse(output_text)
        print(structured_response)
    else:
        print("No response generated")
except Exception as e:
    print("Error parsing response", e)
    print("Raw Response -", response)
