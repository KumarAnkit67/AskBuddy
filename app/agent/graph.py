from langgraph.graph import StateGraph
from langgraph.graph import START

from langgraph.prebuilt import ToolNode

from app.agent.state import AgentState
from app.agent.nodes import chatbot
from app.agent.edges import should_continue
from app.tools.registry import TOOLS

from app.memory.checkpointer import memory

builder = StateGraph(AgentState)

tool_node = ToolNode(TOOLS)

builder.add_node(
    "chatbot",
    chatbot
)

builder.add_node(
    "tools",
    tool_node
)

builder.add_edge(
    START,
    "chatbot"
)

builder.add_conditional_edges(
    "chatbot",
    should_continue
)

builder.add_edge(
    "tools",
    "chatbot"
)

graph = builder.compile(
    checkpointer=memory
)