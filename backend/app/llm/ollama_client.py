
import httpx
import json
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

    async def chat_stream(self, messages: list):

        url = f"{self.base_url}/api/chat"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": True
        }

        try:
            async with httpx.AsyncClient(
                timeout=self.timeout
            ) as client:

                async with client.stream(
                    "POST",
                    url,
                    json=payload
                ) as response:

                    response.raise_for_status()

                    async for line in response.aiter_lines():

                        if not line:
                            continue

                        result = json.loads(line)

                        content = result.get(
                            "message", {}
                        ).get("content", "")

                        if content:
                            yield content

                        if result.get("done"):
                            break

        except httpx.TimeoutException as exc:
            raise RuntimeError(
                "Ollama request timed out."
            ) from exc

        except httpx.ConnectError as exc:
            raise RuntimeError(
                "Could not connect to Ollama. "
                "Please check whether Ollama is running."
            ) from exc

        except httpx.HTTPStatusError as exc:
            raise RuntimeError(
                f"Ollama returned HTTP "
                f"{exc.response.status_code}."
            ) from exc


ollama_client = OllamaClient()
