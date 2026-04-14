"""
Assignment 39: GenAI App Deployment
=====================================
A simple GenAI Q&A chatbot app deployed on:
  - Streamlit Cloud
  - Hugging Face Spaces

Run locally:
  streamlit run app.py
"""

import os
import time
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="GenAI Q&A Assistant",
    page_icon="robot",
    layout="centered",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("GenAI Q&A Assistant")
    st.caption("Deployed on Streamlit Cloud & HuggingFace Spaces")

    # API key input (reads from secrets or env or manual entry)
    api_key = (
        st.secrets.get("GROQ_API_KEY", "")
        if hasattr(st, "secrets") and "GROQ_API_KEY" in st.secrets
        else os.getenv("GROQ_API_KEY", "")
    )
    if not api_key:
        api_key = st.text_input("Groq API Key", type="password",
                                 placeholder="gsk_...",
                                 help="Free at console.groq.com/keys")

    model = st.selectbox("Model", [
        "llama-3.3-70b-versatile",
        "llama3-70b-8192",
        "llama3-8b-8192",
        "mixtral-8x7b-32768",
    ])

    st.divider()
    st.metric("Messages", len(st.session_state.get("messages", [])))
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Deployment targets:")
    st.markdown("- Streamlit Cloud")
    st.markdown("- HuggingFace Spaces")

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Main UI ───────────────────────────────────────────────────────────────────
st.title("GenAI Q&A Assistant")
st.caption("Ask anything. Powered by Groq LLM.")

if not api_key:
    st.warning("Enter your Groq API key in the sidebar to start.")
    st.stop()

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Ask a question ...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking ..."):
            try:
                client = Groq(api_key=api_key)
                t0 = time.perf_counter()
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": "You are a helpful AI assistant. Answer clearly and concisely."},
                        *[{"role": m["role"], "content": m["content"]}
                          for m in st.session_state.messages],
                    ],
                    temperature=0.3,
                    max_tokens=1024,
                )
                latency = (time.perf_counter() - t0) * 1000
                answer  = response.choices[0].message.content.strip()

                st.markdown(answer)
                st.caption(f"Model: {model} | Latency: {latency:.0f}ms")

                st.session_state.messages.append({"role": "assistant", "content": answer})

            except Exception as e:
                st.error(f"Error: {e}")
