import os
from datetime import datetime
from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults

# defining custom tools

@tool
def get_word_length(word:str)-> str:
    """returns the length of a single word"""
    return len(word)

@tool
def get_current_time(timezone:str)-> str:
    """
    Returns the current time in a specified timezone.
    For example, you can use 'America/New_York' or 'Asia/Kolkata'.
    """
    import pytz
    try:
        now = datetime.now(pytz.timezone(timezone))
        return now.strftime("%Y-%m-%d %H:%M:%S %Z")
    except Exception as e:
        return f"Error: {e}. Please use a valid timezone like 'America/New_York'."


tavily_tool =TavilySearchResults(max_results=2)
# --- 3. Inspect the Tools ---
print("--- Inspecting Custom Tools ---")
print(f"Tool Name: {get_word_length.name}")
print(f"Tool Description: {get_word_length.description}")
print(f"Tool Input Schema: {get_word_length.args}\n")
print(f"Tool Name: {get_current_time.name}")
print(f"Tool Description: {get_current_time.description}")
print(f"Tool Input Schema: {get_current_time.args}\n")


tools=[get_word_length,get_current_time,tavily_tool ]
print("--- Tools list created ---")
print(f"Agent will have access to {len(tools)} tools.")

print("\n--- Testing a tool directly ---")
print(f"The time in Bengaluru is: {get_current_time.invoke({'timezone': 'Asia/Kolkata'})}")

