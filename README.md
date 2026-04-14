---
title: GenAI Q&A Assistant
emoji: robot
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.38.0
app_file: app.py
pinned: false
---

# Assignment 39: GenAI App Deployment

A conversational AI Q&A chatbot deployed on Streamlit Cloud and HuggingFace Spaces.
Powered by Groq (llama3-70b-8192).

## Deployment Targets

- **Streamlit Cloud**: https://share.streamlit.io
- **HuggingFace Spaces**: https://huggingface.co/spaces

## Features

- Multi-turn conversation with message history
- Model selection (llama3-70b-8192, llama3-8b-8192, mixtral-8x7b-32768)
- Low-latency responses via Groq API
- Streamlit session state for conversation persistence

## Files

| File | Purpose |
|---|---|
| `app.py` | Streamlit application |
| `requirements.txt` | Python dependencies |
| `.env.example` | Local development template |

## Local Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Set GROQ_API_KEY in .env
streamlit run app.py
```

## Deployment Setup

**Streamlit Cloud:**
1. Push to GitHub
2. Connect at share.streamlit.io
3. Add `GROQ_API_KEY` in app Settings -> Secrets

**HuggingFace Spaces:**
1. Create Streamlit Space at huggingface.co/spaces
2. Upload `app.py` and `requirements.txt`
3. Add `GROQ_API_KEY` in Space Settings -> Repository secrets

## Platform Comparison

| Dimension | Streamlit Cloud | HuggingFace Spaces |
|---|---|---|
| App types | Streamlit only | Streamlit + Gradio + Docker |
| Free compute | 1 CPU, 800MB | 2 CPU, 16GB RAM |
| GPU support | No | Yes (paid) |
| Community | Smaller | Huge ML community |
| Best for | Quick demos | ML showcases, GPU apps |
