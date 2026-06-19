from langchain_groq import ChatGroq

from app.config import MODEL_NAME
from app.tools.registry import TOOLS

llm = ChatGroq(
    model=MODEL_NAME,
    temperature=0
)

llm_with_tools = llm.bind_tools(TOOLS)


def chatbot(state):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }