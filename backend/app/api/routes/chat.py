
from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_service


router = APIRouter()    #APIRouter allows us to organize API endpoints into separate files.

# This tells FastAPI that the endpoint returns the structure defined in ChatResponse.
@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):   #Request validation FastAPI automatically validates the incoming JSON against ChatRequest.

    try:

        response = await chat_service.get_response(message=request.message, history=request.history)

        return ChatResponse(response=response)

    except RuntimeError as exc:

        raise HTTPException(
            status_code=503,
            detail=str(exc)
        ) from exc
