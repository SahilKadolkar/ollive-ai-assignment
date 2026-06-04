# app/app.py

import streamlit as st
from oss_assistant import get_oss_chain, chat_oss
from frontier_assistant import get_frontier_chain, chat_frontier

import os
from dotenv import load_dotenv
load_dotenv()

# LangSmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2", "false")
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "ollive-ai-assignment")

st.set_page_config(page_title="Ollive AI Assignment", page_icon="🤖", layout="wide")
st.title("🤖 LLM Comparison Assistant")
st.caption("Compare LLaMA 3.2 (Open Source) vs GPT-4o-mini (Frontier)")

# Model selector
model_choice = st.sidebar.radio(
    "Choose Model",
    ["LLaMA 3.2 (OSS)", "GPT-4o-mini (Frontier)"]
)

st.sidebar.markdown("---")
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.session_state.history = []
    st.rerun()

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "history" not in st.session_state:
    st.session_state.history = []
if "oss_chain" not in st.session_state:
    with st.spinner("Loading LLaMA 3.2..."):
        st.session_state.oss_chain = get_oss_chain()
if "frontier_chain" not in st.session_state:
    with st.spinner("Loading GPT-4o-mini..."):
        st.session_state.frontier_chain = get_frontier_chain()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if user_input := st.chat_input("Type your message here..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            if model_choice == "LLaMA 3.2 (OSS)":
                response, st.session_state.history = chat_oss(
                    st.session_state.oss_chain,
                    st.session_state.history,
                    user_input
                )
            else:
                response, st.session_state.history = chat_frontier(
                    st.session_state.frontier_chain,
                    st.session_state.history,
                    user_input
                )
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})