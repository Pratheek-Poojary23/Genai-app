
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_service


router = APIRouter()    #APIRouter allows us to organize API endpoints into separate files.

# This tells FastAPI that the endpoint returns the structure defined in ChatResponse.
@router.post("/chat")
async def chat(request: ChatRequest):

    return StreamingResponse(
        chat_service.stream_response(
            message=request.message,
            history=request.history
        ),
        media_type="text/plain"
    )
