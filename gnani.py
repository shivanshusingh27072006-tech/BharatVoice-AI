import os
from dotenv import load_dotenv

load_dotenv()

class GnaniProvider:
    """Provider adapter. Implement requests using the current official Gnani API docs.

    Do not guess endpoints, authentication headers, model IDs, or payload formats.
    Keep all secrets in environment variables.
    """
    def __init__(self):
        self.api_key = os.getenv("GNANI_API_KEY", "")
        self.base_url = os.getenv("GNANI_BASE_URL", "")
        self.chat_path = os.getenv("GNANI_CHAT_PATH", "")

    def _configured(self):
        return bool(self.api_key and self.base_url and self.chat_path)

    async def chat(self, message: str) -> str:
        if not self._configured():
            raise NotImplementedError(
                "Gnani is not configured. Add documented values to backend/.env "
                "and implement the documented request mapping in gnani.py."
            )
        raise NotImplementedError(
            "Provider credentials are present, but the official Gnani request/response "
            "mapping still needs to be implemented from your API documentation."
        )

    async def transcribe(self, audio: bytes, filename: str, content_type: str) -> str:
        raise NotImplementedError("Connect this method to the official Gnani Prisma speech-to-text API.")

    async def speak(self, text: str) -> str:
        raise NotImplementedError("Connect this method to the official Gnani Timbre text-to-speech API.")
