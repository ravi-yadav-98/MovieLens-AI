# Standard library imports
from typing import TypedDict, List

# Third-party imports
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from pydantic import BaseModel, Field
from config import Config
from tools import youtube_search

config = Config()
# Initialize the language model
llm = ChatOpenAI(model="gpt-4.1", temperature=0.7, api_key=config.OPENAI_API_KEY)

# Available tools for the agent
tools = [youtube_search]


# System prompt for the YouTube Review Agent
system_message = (
    "You are a YouTube Review Agent. Use available tools to search for YouTube videos based on user queries. "
    "Provide relevant video titles and URLs in your responses.\n\n"
    "When a user provides a query, use the youtube_search tool to find matching videos."
)

# Define Pydantic Models for Structured Output


# Define States (for compatibility)
class Input(TypedDict):
    """ Input Schema for YouTube Review Agent. """
    query: str  # The search query provided by the user

class Output(TypedDict):
    """ Output Schema for YouTube Review Agent. """
    video_titles: List[str]  # List of video titles matching the query
    video_urls  : List[str]    # List of corresponding video URLs


# Create the agent with structured output
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_message,
    response_format=ToolStrategy(Output)
)


# Run the agent
def run_agent(search_query: str) -> dict:
    """
    Run the YouTube Review Agent with the given search query.
    Args:
        search_query (str): The search query provided by the user.
    Returns:
        dict: The structured output from the agent containing video titles and URLs.
        
    """
    content = f"Find YouTube videos related to {search_query}."
    
    response = agent.invoke(input={
        "messages": [
            {"role": "user", "content": content}
        ]
    })
    
    return response["structured_response"]


if __name__ == "__main__":
    # Example usage
    result = run_agent(
        search_query="Top 10 programming languages in 2024"
    )
    print(result)           

