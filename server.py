# Import the necessary components
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from langserve import add_routes
from typing import Dict
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# Load environment variables
load_dotenv()

# We'll use the simple conversational chain from Lesson 11
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Create the FastAPI App
app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A simple API server using LangChain's Runnable interfaces",
)

# 2. Set up the chain (same as lesson 11)
google_api_key = os.getenv("GEMINI_API_KEY")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Answer all questions to the best of your ability."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}"),
])

model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash-latest", 
    temperature=0.3,
    google_api_key=google_api_key
)
output_parser = StrOutputParser()

chain = prompt | model | output_parser

# 3. Set up memory store
store = {}

def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    """Factory function to get a chat history object for a given session."""
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# 4. Create the conversational chain
conversational_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="chat_history",
)

# 5. Add the chain route
add_routes(
    app,
    conversational_chain,
    path="/chat",
)

# 6. Add a simple root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the LangChain Server!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)