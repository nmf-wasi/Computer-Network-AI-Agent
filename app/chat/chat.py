from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from app.tools.tools import add, multiply
from app.db.chroma import search_notes
from dotenv import load_dotenv
import logging
import time

load_dotenv()
MODEL = "gemini-3.5-flash-lite"

SYSTEM = """You answer questions about user's computer networks notes.
- Use search_notes for any networks question.
- After facts from the notes, cite the page like (page 20).
- If the notes don't have it or the tool fails, say so. If you then user your own knowledge, start that part with "Not from your notes : ".
"""

tools = [multiply, add, search_notes]

llm = ChatGoogleGenerativeAI(model=MODEL).bind_tools(tools=tools)
logger = logging.getLogger(__name__)


def call_model(state: MessagesState):
    """Create a message and send the message with system instruction"""
    messages = ["system", SYSTEM] + state["messages"]
    return {"messages": [llm.invoke(messages)]}


# the graph

builder = StateGraph(MessagesState)
builder.add_node("model", call_model)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "model")
builder.add_conditional_edges("model", tools_condition)
builder.add_edge("tools", "model")
graph = builder.compile()


def ask(question: str) -> str:
    logger.info("question: %s", question)
    start = time.perf_counter()
    try:
        result = graph.invoke(
            {"messages": [("user", question)]}, {"recursion_limit": 12}
        )
    except Exception:
        logger.exception("agent failed")
        raise
    for m in result["messages"]:
        for call in getattr(m, "tool_calls", []):
            logger.info("tool: %s %s", call["name", call["args"]])
    logger.info("done in %.2fs", time.perf_counter() - start)
    return result["messages"][-1].text
