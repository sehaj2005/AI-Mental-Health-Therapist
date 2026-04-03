## AI Mental Health ChatBot

This repository contains:

- A Streamlit chatbot UI (`test/frontend.py`)
- A FastAPI backend (`test/backend/main.py`) that uses LangGraph/LangChain to route user messages to tools
- A Streamlit "Project Details Form" (`main.py`) (separate from the chatbot)

The mental-health assistant is designed to provide supportive, non-clinical guidance. It can also trigger an emergency call via Twilio when the agent decides it’s appropriate.

## Prerequisites

1. Python 3.11+ (repo pins Python `3.14` via `.python-version`)
2. Ollama installed and running
   - The agent uses model `alibayram/medgemma:4b`
   - Pull it if needed: `ollama pull alibayram/medgemma:4b`
3. API keys / credentials (see Configuration)

## Install dependencies

From the repo root (`AI-MentalHealthChatBot`):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install "fastapi>=0.124.4" "langchain>=1.2.0" "langchain-openai>=1.1.6" "langgraph>=1.0.5" "ollama>=0.6.1" "pydantic>=2.12.5" "requests>=2.32.5" "streamlit>=1.52.1" "twilio>=9.9.0" "uvicorn>=0.38.0"
```

## Configuration (required)

The FastAPI backend loads credentials from `test/backend/config.py`:

- `OPENAI_API_KEY`
- `OPENAI_BASE_URL` (e.g. Groq OpenAI-compatible endpoint)
- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_FROM_NUMBER`
- `EMERGENCY_CONTACT`

> Note: The repo intentionally does not include `test/backend/config.py` (it's listed in `.gitignore`). Create it locally.

### Create `test/backend/config.py`

Example template (put your values in environment variables, not in source control):

```python
import os

OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
OPENAI_BASE_URL = os.environ.get("OPENAI_BASE_URL", "https://api.groq.com/openai/v1")

TWILIO_ACCOUNT_SID = os.environ["TWILIO_ACCOUNT_SID"]
TWILIO_AUTH_TOKEN = os.environ["TWILIO_AUTH_TOKEN"]
TWILIO_FROM_NUMBER = os.environ["TWILIO_FROM_NUMBER"]
EMERGENCY_CONTACT = os.environ["EMERGENCY_CONTACT"]
```

### Set environment variables (PowerShell)

```powershell
$env:OPENAI_API_KEY="YOUR_KEY"
$env:OPENAI_BASE_URL="https://api.groq.com/openai/v1"

$env:TWILIO_ACCOUNT_SID="YOUR_SID"
$env:TWILIO_AUTH_TOKEN="YOUR_TOKEN"
$env:TWILIO_FROM_NUMBER="+15555555555"
$env:EMERGENCY_CONTACT="YOUR_EMERGENCY_NUMBER"
```

## Run the backend (FastAPI)

From the repo root:

```powershell
uvicorn test.backend.main:app --reload --host 127.0.0.1 --port 8000
```

The backend exposes:

- `POST /chat`
  - Request JSON: `{ "message": "..." }`
  - Response JSON: `{ "response": "...", "tool_called": "..." }`

## Run the chatbot UI (Streamlit)

```powershell
streamlit run test/frontend.py --server.port 8501
```

Then open the URL Streamlit prints (typically `http://localhost:8501`).

## Run the other Streamlit app (Project Details Form)

```powershell
streamlit run main.py --server.port 8502
```

## Safety note

This project is not a medical device and does not provide professional diagnosis or treatment.
If a user may be in immediate danger, seek local emergency services or contact a trusted person immediately.

