"""
========================================================
GENAI LOCAL ASSISTANT - APPLICATION WORKFLOW
========================================================

1. APPLICATION STARTUP
   - FastAPI application starts.
   - Application configuration is loaded from core/config.py.
   - API routes are registered.

2. USER SENDS A MESSAGE
   - User enters a message in the React frontend.
   - React sends an HTTP POST request to:
     /api/v1/chat

3. API ROUTE HANDLES THE REQUEST
   - Request is received by api/routes/chat.py.
   - ChatRequest schema validates the input.
   - Invalid input returns a validation error (HTTP 422).

4. SERVICE PROCESSES THE REQUEST
   - The API route calls ChatService.
   - ChatService coordinates the chat operation.
   - It forwards the user's message to OllamaClient.

5. OLLAMA CLIENT COMMUNICATES WITH THE MODEL
   - OllamaClient sends an HTTP request to Ollama.
   - Ollama loads the configured model (qwen3:4b).
   - The model generates a response.
   - OllamaClient receives the generated response.

6. RESPONSE RETURNS TO THE FRONTEND
   - ChatService returns the model response.
   - API route creates a ChatResponse.
   - FastAPI sends the response as JSON.
   - React displays the response to the user.

7. ERROR HANDLING
   - Invalid input: HTTP 422.
   - Ollama unavailable: HTTP 503.
   - Request timeout: HTTP 503.

========================================================
REQUEST FLOW

React Frontend
      |
      | POST /api/v1/chat
      v
FastAPI Application (main.py)
      |
      v
API Route (api/routes/chat.py)
      |
      v
Request Schema (schemas/chat.py)
      |
      v
Chat Service (services/chat_service.py)
      |
      v
Ollama Client (llm/ollama_client.py)
      |
      | HTTP Request
      v
Ollama Runtime
      |
      v
Qwen3:4B Model
      |
      | Generated Response
      v
Ollama Client
      |
      v
Chat Service
      |
      v
API Route
      |
      v
FastAPI JSON Response
      |
      v
React Frontend
      |
      v
Display Response to User

========================================================
"""


from fastapi import FastAPI

from app.api.routes import chat
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="A local GenAI application powered by Ollama",
    version="1.0.0"
)


@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "application": "genai-assistant"
    }

# Register chat routes
app.include_router(
    chat.router,
    prefix="/api/v1",                 # POST /api/v1/chat
    tags=["Chat"]
)


# TO RUN THE APPLICATION: python -m uvicorn app.main:app --reload