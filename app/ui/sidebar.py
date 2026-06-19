import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.title("AskBuddy")
        st.divider()
        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.rerun()