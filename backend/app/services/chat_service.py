
from app.llm.ollama_client import ollama_client
from app.core.config import settings

"""
Our Ollama client knows how to communicate with Ollama.
But the chat service knows how our application should process a chat request.
"""

class ChatService:

    async def stream_response(
        self,
        message: str,
        history: list
    ):

        # Keep only the latest conversation messages
        limited_history = history[-settings.CHAT_HISTORY_LIMIT:]

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Answer clearly and accurately."
                )
            }
        ]

        # Add limited conversation history
        for item in limited_history:
            messages.append({
                "role": item.role,
                "content": item.content
            })

        # Add current user message
        messages.append({
            "role": "user",
            "content": message
        })

        # Stream response from Ollama
        async for chunk in ollama_client.chat_stream(messages):
            yield chunk


chat_service = ChatService()