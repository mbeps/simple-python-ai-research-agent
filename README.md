# Simple Python Research AI Agent

An AI-powered research assistant agent that autonomously conducts research by selecting and using the most appropriate tools for each query. The agent uses Claude 3.5 Sonnet as a decision-making language model to evaluate user queries, determine which tools to invoke (web search, Wikipedia, file persistence), synthesise findings from multiple sources, and return structured, validated responses. This implements a Tool-Augmented Language Model (TALM) architecture where the AI acts as the orchestrator.

## Features

- **Autonomous Tool Selection**: Claude evaluates each query and decides which tools are most useful
- **Web Research**: Retrieve current information using DuckDuckGo web search
- **Knowledge Base Lookups**: Query Wikipedia for factual background and structured information
- **Information Synthesis**: Combine results from multiple sources into coherent summaries
- **Structured Responses**: Validated output with Pydantic schema (topic, summary, sources, tools used)
- **Tool Transparency**: Audit trail showing which tools were invoked for each query
- **Persistent Output**: Results saved with ISO timestamps for historical record
- **Interactive CLI**: Simple prompt-based interface for research queries

## Requirements

- Python 3.12 with UV or higher
- Anthropic API key (for Claude access)
- Internet connection (for web search and Wikipedia queries)

## Stack

- [**LangChain**](https://www.langchain.com/): Framework for building agent applications with tool orchestration and message handling
- [**Claude 3.5 Sonnet**](https://www.anthropic.com/): Language model that makes autonomous decisions about tool selection and synthesis
- [**DuckDuckGo**](https://duckduckgo.com/): Search engine providing free web search without API keys
- [**Wikipedia**](https://www.wikipedia.org/): Knowledge base for structured information and background facts
- [**Pydantic**](https://docs.pydantic.dev/): Data validation library for ensuring structured, type-safe responses

## Design

### Architecture

The agent implements a Tool-Augmented Language Model (TALM) pattern. Claude is the core decision-maker that receives user queries, evaluates available tools, and autonomously selects which ones to invoke. The agent never follows a fixed pipeline; instead, Claude reasons about the best approach for each specific query.

### Data Flow

```
User Query (CLI Prompt)
    ↓
Agent creates HumanMessage with query
    ↓
Agent.invoke() passes query, tools, and system instructions to Claude
    ↓
Claude evaluates query and selects tools:
    ├→ search_tool (DuckDuckGo) → web results with URLs
    ├→ wiki_tool (Wikipedia) → knowledge base summaries
    └→ save_tool → optional persistence
    ↓
Claude synthesises tool outputs into ResearchResponse format
    ↓
PydanticOutputParser validates response against ResearchResponse schema
    ↓
Structured output (JSON) returned to user
```

### Key Components

- **main.py**: Initialises the LLM, creates the agent, handles user interaction
- **responses/research/models.py**: Defines ResearchResponse schema with topic, summary, sources, and tools_used fields
- **tools/search/duckduckgo.py**: Web search tool for current information
- **tools/knowledge/wikipedia.py**: Knowledge base lookups with configurable result limits
- **tools/file_io/text.py**: Persistence layer with timestamp-based audit trail

## Setting Up Project

### 1. Clone Repository

Clone the repository to your machine:

```bash
git clone git@github.com:mbeps/simple-python-ai-research-agent.git
cd simple-python-ai-research-agent
```

### 3. Install Dependencies

Use uv to install all project dependencies and create a virtual environment:

```bash
uv sync
```

### 4. Create Environment File

Create a `.env` file at the root of the project directory:

```bash
touch .env
```

Add the following environment variable to the file:

```
ANTHROPIC_API_KEY=sk-ant-...
```

**Environment Variable Descriptions:**

- `ANTHROPIC_API_KEY`: Your Anthropic API key for accessing Claude 3.5 Sonnet. Obtain this from the [Anthropic Console](https://console.anthropic.com/). This is required to run the agent.

### 5. Run the Agent

Start the agent with the following command:

```bash
uv run main.py
```

The agent will prompt you with "What can i help you research?". Enter a research query and press Enter. The agent will autonomously select tools, conduct research, and return a structured response.

## Usage

### Basic Research Query

Once the agent is running, enter a research query when prompted:

```
What can i help you research? What are the latest developments in quantum computing?
```

The agent returns a structured response containing:

- **topic**: Your original query
- **summary**: Synthesised findings from selected tools
- **sources**: URLs and references used
- **tools_used**: List of tools invoked (e.g., ["search_tool", "wiki_tool"])

### Example Output

```json
{
  "topic": "What are the latest developments in quantum computing?",
  "summary": "Recent advances in quantum computing include...",
  "sources": [
    "https://example.com/quantum-article",
    "https://en.wikipedia.org/wiki/Quantum_computing"
  ],
  "tools_used": ["search_tool", "wiki_tool"]
}
```

### Automatic Result Saving

The agent may automatically save results to a text file with a timestamp. Results are appended to `research_output.txt` (or a filename you specify) with ISO-formatted timestamps for audit trails.

## References

- [LangChain Documentation](https://docs.langchain.com/): Learn about the agent framework and tool integration
- [Anthropic Claude Documentation](https://docs.anthropic.com/): Details on Claude models and API usage
- [Pydantic Documentation](https://docs.pydantic.dev/): Schema validation and data serialisation
- [DuckDuckGo Search](https://duckduckgo.com/): Free web search engine
- [Wikipedia API](https://www.mediawiki.org/wiki/API/Main_Page): Knowledge base access
- [uv Package Manager](https://docs.astral.sh/uv/): Python project and dependency management