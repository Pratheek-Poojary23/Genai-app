
import httpx

from app.core.config import settings


class OllamaClient:

    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL
        self.timeout = settings.OLLAMA_TIMEOUT

    async def generate(self, prompt: str) -> str:
        """ Our application needs to wait for Ollama to generate an answer.
            LLM generation can take several seconds.
            Using asynchronous HTTP requests allows FastAPI to handle other requests while 
            waiting for Ollama, instead of blocking the event loop."""

        url = f"{self.base_url}/api/generate"

        payload = {
            "model": self.model,
            "prompt": prompt,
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

                return result["response"]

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
