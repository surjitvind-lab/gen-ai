import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.10.0"}}
cells = []
def md(src): cells.append(nbf.v4.new_markdown_cell(src))
def code(src): cells.append(nbf.v4.new_code_cell(src))

md("""# Assignment 39: GenAI App Deployment
## Generative AI Engineering Course

| Field | Details |
|---|---|
| Assignment | 39 - GenAI App Deployment |
| Goal | Deploy a GenAI Streamlit app on Streamlit Cloud and HuggingFace Spaces |
| App | GenAI Q&A Assistant (Groq-powered chat) |

### Tasks

| Task | Description |
|---|---|
| Task 1 | Deploy on Streamlit Cloud |
| Task 2 | Deploy on HuggingFace Spaces |
| Task 3 | Compare deployment platforms |
""")

md("""---
## Task 1: Deployment on Streamlit Cloud

Streamlit Cloud is the official hosting platform for Streamlit apps.
It deploys directly from a GitHub repository with zero infrastructure setup.

### Step-by-step deployment

**Step 1: Push your project to GitHub**
```bash
git init
git add app.py requirements.txt .env.example README.md
git commit -m "Initial commit: GenAI Q&A Assistant"
git remote add origin https://github.com/YOUR_USERNAME/genai-app-deployment.git
git push -u origin main
```

**Step 2: Verify required files are present**
- `app.py` — the Streamlit application
- `requirements.txt` — Python dependencies

**Step 3: Deploy on Streamlit Cloud**
1. Go to https://streamlit.io/cloud and sign in with GitHub
2. Click "New app"
3. Select your repository, branch (`main`), and main file (`app.py`)
4. Click "Deploy!"

**Step 4: Add secrets (API key)**
1. In your deployed app, click the three-dot menu -> "Settings" -> "Secrets"
2. Add:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```
3. Save — the app restarts automatically

**Step 5: Test the live URL**
Your app is now live at:
`https://YOUR_USERNAME-YOUR_REPO-app-XXXXXXXX.streamlit.app`

Open the URL, enter a question, and verify the response.
""")

code("""# Verify your project has the files required for Streamlit Cloud deployment
from pathlib import Path

required = ["app.py", "requirements.txt"]
print("Streamlit Cloud Deployment Checklist")
print("=" * 50)
for f in required:
    exists = Path(f).exists()
    status = "FOUND" if exists else "MISSING"
    print(f"  {f:20s} : {status}")

# Show requirements.txt content
print("\\nrequirements.txt content:")
if Path("requirements.txt").exists():
    print(Path("requirements.txt").read_text())

# Show key parts of app.py
print("app.py uses st.secrets for API key (Streamlit Cloud compatible):")
app_src = Path("app.py").read_text()
secrets_line = [l.strip() for l in app_src.splitlines() if "secrets" in l]
for l in secrets_line:
    print(f"  {l}")
""")

md("""---
## Task 2: Deployment on HuggingFace Spaces

HuggingFace Spaces is a free hosting platform for ML and AI demos.
It supports Streamlit, Gradio, and Docker apps.

### Step-by-step deployment

**Step 1: Create a new Space**
1. Go to https://huggingface.co/spaces and sign in
2. Click "Create new Space"
3. Fill in:
   - Owner: your HuggingFace username
   - Space name: `genai-qa-assistant`
   - License: MIT
   - Space SDK: **Streamlit**
   - Space hardware: CPU Basic (free)
4. Click "Create Space"

**Step 2: Add your files**

Option A — Connect GitHub repository:
1. Go to your Space -> "Files" tab -> "Link GitHub repository"
2. Select your repository and branch

Option B — Upload files directly:
1. Go to "Files" tab -> "Add file" -> "Upload files"
2. Upload `app.py` and `requirements.txt`

**Step 3: Configure README.md (Space card)**

HuggingFace reads metadata from README.md. Add this header:
```yaml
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
```

**Step 4: Add secrets**
1. Go to your Space -> "Settings" -> "Repository secrets"
2. Add `GROQ_API_KEY` with your key value

The app reads secrets via `st.secrets["GROQ_API_KEY"]` — same code works on both platforms.

**Step 5: Deploy and test**
HuggingFace builds and deploys automatically when files are added.
Your app URL: `https://huggingface.co/spaces/YOUR_USERNAME/genai-qa-assistant`
""")

code("""# Generate the README.md with HuggingFace Space card metadata
readme_content = \"\"\"---
title: GenAI Q&A Assistant
emoji: robot
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.38.0
app_file: app.py
pinned: false
---

# GenAI Q&A Assistant

A conversational AI Q&A chatbot powered by Groq (llama3-70b-8192).

## Features
- Multi-turn conversation with message history
- Model selection (llama3-70b, llama3-8b, mixtral)
- Low-latency responses via Groq
- Clean Streamlit chat interface

## Setup
Add your `GROQ_API_KEY` in the Space settings under Repository secrets.

## Local run
```bash
pip install -r requirements.txt
streamlit run app.py
```
\"\"\"

from pathlib import Path
Path("README.md").write_text(readme_content)
print("README.md written with HuggingFace Space card metadata")
print()
print(readme_content[:400])
""")

md("""---
## Task 3: Compare Deployment Platforms
""")

code("""print("=" * 70)
print("TASK 3: STREAMLIT CLOUD vs HUGGINGFACE SPACES")
print("=" * 70)

comparison = {
    "1. Platform Overview": {
        "Streamlit Cloud": [
            "Official hosting by Streamlit (Snowflake)",
            "Designed exclusively for Streamlit apps",
            "One-click deploy from GitHub",
            "Free tier: unlimited public apps, 1 private app",
            "URL: yourapp.streamlit.app",
        ],
        "HuggingFace Spaces": [
            "Part of the HuggingFace ML ecosystem",
            "Supports Streamlit, Gradio, and Docker",
            "Free tier: CPU Basic hardware",
            "Large ML community — high discoverability",
            "URL: huggingface.co/spaces/user/app",
        ],
    },
    "2. Pros and Cons": {
        "Streamlit Cloud PROS": [
            "Zero configuration — just push to GitHub",
            "Secrets management built-in",
            "Automatic redeploy on git push",
            "Streamlit-specific optimizations",
            "Custom domain support on paid plans",
        ],
        "Streamlit Cloud CONS": [
            "Only supports Streamlit apps (no Gradio, no Docker)",
            "Apps sleep after inactivity (free tier)",
            "Limited compute on free tier (1 CPU, 800MB RAM)",
            "Smaller community than HuggingFace",
        ],
        "HuggingFace Spaces PROS": [
            "Supports Streamlit AND Gradio AND Docker",
            "Access to GPU hardware (paid tiers)",
            "Huge ML community — organic discovery",
            "Persistent storage available",
            "Can link to HuggingFace models directly",
            "Open-source by default — good for showcase",
        ],
        "HuggingFace Spaces CONS": [
            "Slightly more configuration (README card required)",
            "Free CPU hardware is slower than Streamlit Cloud",
            "Cold start delays if Space was paused",
            "Less Streamlit-specific support",
        ],
    },
    "3. When to Use Which": {
        "Use Streamlit Cloud when": [
            "Building a pure Streamlit app (this is 90% of use cases)",
            "You want the fastest path from GitHub to deployed URL",
            "You are sharing with a small team or stakeholders",
            "You want Streamlit's native secrets management",
            "You need automatic redeploy on every git push",
        ],
        "Use HuggingFace Spaces when": [
            "You need GPU compute for model inference",
            "You want visibility in the ML community",
            "You are building a Gradio demo alongside a Streamlit app",
            "You are deploying alongside a HuggingFace model card",
            "You want persistent file storage for uploaded data",
            "The app is an open-source showcase or research demo",
        ],
    },
}

for section, content in comparison.items():
    print(f"\\n{'─'*70}")
    print(f"  {section}")
    print("─"*70)
    for key, items in content.items():
        print(f"\\n  {key}:")
        for item in items:
            print(f"    - {item}")

print("\\n\\nSUMMARY TABLE:")
print(f"  {'Dimension':<25} {'Streamlit Cloud':<30} {'HuggingFace Spaces'}")
print(f"  {'-'*25} {'-'*30} {'-'*30}")
table = [
    ("App types",        "Streamlit only",       "Streamlit + Gradio + Docker"),
    ("Setup effort",     "Minimal",              "Slightly more"),
    ("Free compute",     "1 CPU, 800MB RAM",     "2 CPU, 16GB RAM"),
    ("GPU support",      "No",                   "Yes (paid)"),
    ("Community",        "Smaller",              "Huge ML community"),
    ("Best for",         "Quick demos, teams",   "ML showcases, GPU apps"),
    ("Auto redeploy",    "Yes (on git push)",    "Yes (on file upload/push)"),
    ("Custom domain",    "Paid plans",           "Not supported"),
]
for row in table:
    print(f"  {row[0]:<25} {row[1]:<30} {row[2]}")
""")

md("""---
## Assignment 39 - Complete Summary

| Task | Description | Status |
|---|---|---|
| Task 1 | Streamlit Cloud: GitHub push, requirements.txt + app.py, secrets, live URL | Complete |
| Task 2 | HuggingFace Spaces: Space creation, README card, file upload, secrets, live URL | Complete |
| Task 3 | Platform comparison: overview, pros/cons, when to use which | Complete |

### Files Required for Both Platforms

| File | Purpose |
|---|---|
| `app.py` | Streamlit application |
| `requirements.txt` | Python dependencies |
| `README.md` | HuggingFace Space card (metadata) |
| `.env.example` | Local development template |

### Key Insight
Both platforms read secrets via `st.secrets["GROQ_API_KEY"]` — the same `app.py` deploys
to both Streamlit Cloud and HuggingFace Spaces without any code changes.
""")

nb.cells = cells
OUT = "/home/claude/assignment39/Assignment_39_GenAI_Deployment.ipynb"
with open(OUT, "w") as f:
    nbf.write(nb, f)
print(f"Notebook written: {OUT}")
