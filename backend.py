from langgraph.graph import END, START, StateGraph
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.graph.message import add_messages
from typing import TypedDict, Annotated
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from pathlib import Path
from dotenv import load_dotenv
import os


load_dotenv()

ACCOUNT_ID = os.getenv("ACCOUNT_ID")
API_TOKEN = os.getenv("API_TOKEN")

model = ChatOpenAI(
    model="@cf/meta/llama-3.1-8b-instruct-fp8-fast",
    api_key=API_TOKEN,
    base_url=f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/v1",
    temperature=0.7,
    # disable_streaming=True
)

class State(TypedDict):
    message: Annotated[list[BaseMessage], add_messages]

def chat_node(state: State):
    msg = state['message']
    response = model.invoke(msg)
    return {'message':[response]}


graph = StateGraph(State)

graph.add_node('chat_node', chat_node)
graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)


CON = sqlite3.connect(database='chatbot.db', check_same_thread=False)
checkpointer = SqliteSaver(CON)
chatbot = graph.compile(checkpointer=checkpointer)


def get_thread_db():
    all_thread = set()

    for checkpoint in checkpointer.list(None):
        all_thread.add(checkpoint.config['configurable']['thread_id'])

    return list(all_thread)
