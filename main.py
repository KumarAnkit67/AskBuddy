import streamlit as st

from langchain_core.messages import HumanMessage

from app.agent.graph import graph
from app.memory.store import get_config

from app.ui.chat import render_chat
from app.ui.sidebar import render_sidebar

st.set_page_config(
    page_title="AskBuddy",
    page_icon="🤖",
    layout="wide"
)

render_sidebar()

st.title("🤖 AskBuddy")
st.caption("LangGraph + Groq + Tavily")

render_chat()

prompt = st.chat_input(
    "Ask anything..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    config = get_config(
        "default-thread"
    )

    response = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=prompt
                )
            ]
        },
        config=config
    )

    answer = response["messages"][-1].content

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)