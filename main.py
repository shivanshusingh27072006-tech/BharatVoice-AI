from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.providers.gnani import GnaniProvider

app = FastAPI(title="BharatVoice AI", version="1.0.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=False,
    allow_methods=["*"], allow_headers=["*"]
)
provider = GnaniProvider()

class ChatRequest(BaseModel):
    message: str

class SpeakRequest(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok", "app": "BharatVoice AI"}

@app.post("/api/chat")
async def chat(body: ChatRequest):
    if not body.message.strip():
        raise HTTPException(400, "Message cannot be empty")
    try:
        return {"reply": await provider.chat(body.message)}
    except NotImplementedError as exc:
        raise HTTPException(503, str(exc))

@app.post("/api/transcribe")
async def transcribe(audio: UploadFile = File(...)):
    if not audio.content_type or not audio.content_type.startswith("audio/"):
        raise HTTPException(415, "Please upload an audio file")
    data = await audio.read()
    if len(data) > 15 * 1024 * 1024:
        raise HTTPException(413, "Audio file must be under 15 MB")
    try:
        return {"text": await provider.transcribe(data, audio.filename or "audio.webm", audio.content_type)}
    except NotImplementedError as exc:
        raise HTTPException(503, str(exc))

@app.post("/api/speak")
async def speak(body: SpeakRequest):
    if not body.text.strip():
        raise HTTPException(400, "Text cannot be empty")
    try:
        audio = await provider.speak(body.text)
        return {"audio_base64": audio}
    except NotImplementedError as exc:
        raise HTTPException(503, str(exc))
