# BharatVoice AI

A bilingual Hindi-English voice assistant starter for speech-to-text, reasoning, and text-to-speech.

## Features
- FastAPI backend with `/health`, `/api/chat`, `/api/transcribe`, and `/api/speak` endpoints.
- Browser frontend with text chat and optional microphone capture.
- Provider adapter designed for your Gnani AI credentials.
- Environment-based secrets; no API key is committed.

## Important
This repository is an integration-ready application scaffold. You must add valid Gnani API credentials and map the provider's current request/response format in `backend/app/providers/gnani.py`. The exact endpoint and payload are intentionally not guessed.

## Run
1. Install Python 3.10+.
2. `cd backend`
3. Create a virtual environment: `python -m venv .venv`
4. Activate it, then `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your API key and documented provider endpoint.
6. `uvicorn app.main:app --reload`
7. Open `frontend/index.html` in a browser (or serve the frontend with a local static server).

## API
- `GET /health`
- `POST /api/chat` with `{"message":"नमस्ते"}`
- `POST /api/transcribe` accepts an audio upload; returns a clear configuration message until provider adapter is completed.
- `POST /api/speak` with `{"text":"नमस्ते"}`; returns a clear configuration message until provider adapter is completed.

## Security
Never commit `.env`, API keys, private audio, or user data. Use HTTPS and authentication before public deployment.
