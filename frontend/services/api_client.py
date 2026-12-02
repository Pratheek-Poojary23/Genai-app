
import requests


BACKEND_URL = "http://localhost:8000"

CHAT_ENDPOINT = f"{BACKEND_URL}/api/v1/chat"


def stream_message(message: str, history: list):

    payload = {
        "message": message,
        "history": history
    }

    try:
        with requests.post(
            CHAT_ENDPOINT,
            json=payload,
            stream=True,
            timeout=(10, 180)
        ) as response:

            response.raise_for_status()

            response.encoding = "utf-8"

            for chunk in response.iter_content(
                chunk_size=1,
                decode_unicode=True
            ):

                if chunk:
                    yield chunk

    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "The AI response took too long."
        ) from exc

    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Cannot connect to FastAPI. "
            "Please check whether the backend is running."
        ) from exc

    except requests.exceptions.HTTPError as exc:

        status_code = exc.response.status_code

        if status_code == 422:
            raise RuntimeError(
                "Invalid message or conversation history."
            ) from exc

        if status_code == 503:
            raise RuntimeError(
                "Ollama is unavailable."
            ) from exc

        raise RuntimeError(
            f"Backend returned HTTP {status_code}."
        ) from exc

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            "An error occurred while receiving the AI response."
        ) from exc
