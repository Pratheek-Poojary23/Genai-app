
from app.llm.ollama_client import ollama_client

"""
Our Ollama client knows how to communicate with Ollama.
But the chat service knows how our application should process a chat request.
"""

class ChatService:

    async def get_response(self, message: str) -> str:

        # Send the user's message to Ollama
        response = await ollama_client.generate(message)

        # Return the generated response
        return response


chat_service = ChatService()
