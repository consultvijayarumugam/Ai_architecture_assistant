import streamlit as st
import requests

API_URL = "http://backend:8000/chat"

st.set_page_config(
    page_title="AI Architecture Assistant",
    page_icon="🤖",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 AI Architecture Assistant")
st.caption("Hybrid RAG • FastAPI • FAISS • Neo4j Ready")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask anything from your documents...")

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = requests.post(
                API_URL,
                json={
                    "question":question
                }
            )

            answer = response.json()["answer"]

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )