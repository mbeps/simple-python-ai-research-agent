"""Text file saving utility."""

from langchain.tools import tool
from datetime import datetime


@tool
def save_tool(data: str, filename: str = "research_output.txt") -> str:
    """Saves structured research data to a text file.

    Args:
        data: The structured research data to save
        filename: Optional filename (default: research_output.txt)

    Returns:
        Confirmation message with file path
    """
    timestamp: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text: str = (
        f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"
    )

    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)

    return f"Data successfully saved to {filename}"
