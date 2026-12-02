
from app.llm.ollama_client import ollama_client

"""
Our Ollama client knows how to communicate with Ollama.
But the chat service knows how our application should process a chat request.
"""

class ChatService:

    async def stream_response(self, message: str, history: list) -> str:

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Answer clearly and accurately."
                )
            }
        ]

        for item in history:
            messages.append({
                "role": item.role,
                "content": item.content
            })

        messages.append({
            "role": "user",
            "content": message
        })

        async for chunk in ollama_client.chat_stream(messages):
            yield chunk


chat_service = ChatService()
