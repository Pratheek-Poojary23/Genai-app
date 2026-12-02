
import requests


# FastAPI backend configuration
BACKEND_URL = "http://localhost:8000"

CHAT_ENDPOINT = f"{BACKEND_URL}/api/v1/chat"


def send_message(message: str, history: list) -> str:
    """
    Send user message to FastAPI backend
    and return the generated AI response.
    """

    payload = {
        "message": message,
        "history": history
    }

    try:
        response = requests.post(           # 	Sends the message to FastAPI
            CHAT_ENDPOINT,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "The AI response took too long. Please try again."
        )

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Cannot connect to FastAPI. "
            "Please check whether the backend is running."
        )

    except requests.exceptions.HTTPError as exc:
        status_code = exc.response.status_code

        if status_code == 422:
            raise RuntimeError(
                "Invalid message. Please check your input."
            ) from exc

        if status_code == 503:
            raise RuntimeError(
                "Ollama is unavailable. Please check Ollama."
            ) from exc

        raise RuntimeError(
            f"Backend returned an error: HTTP {status_code}"
        ) from exc

    except (ValueError, KeyError):
        raise RuntimeError(
            "Received an invalid response from the backend."
        )
