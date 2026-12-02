
import httpx

from app.core.config import settings

""" 
Our application needs to wait for Ollama to generate an answer.
LLM generation can take several seconds.
Using asynchronous HTTP requests allows FastAPI to handle other requests while 
waiting for Ollama, instead of blocking the event loop.
"""
class OllamaClient:

    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL
        self.timeout = settings.OLLAMA_TIMEOUT


    async def chat(self, messages: list) -> str:
        

        url = f"{self.base_url}/api/chat"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        try:
            async with httpx.AsyncClient(
                timeout=self.timeout
            ) as client:

                response = await client.post(
                    url,
                    json=payload
                )

                response.raise_for_status()

                result = response.json()

                return result["message"]["content"]

        except httpx.TimeoutException as exc:
            raise RuntimeError(
                "Ollama request timed out"
            ) from exc

        except httpx.ConnectError as exc:
            raise RuntimeError(
                "Could not connect to Ollama. "
                "Please check whether Ollama is running."
            ) from exc


ollama_client = OllamaClient()
