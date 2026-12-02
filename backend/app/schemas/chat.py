"""
A schema defines what data our application expects and what it returns.
"""


from pydantic import BaseModel, Field
from typing import Literal


# ChatMessage: Defines the structure of a conversation message.
class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]       # role: Identifies whether a message came from the user or assistant.
    content: str = Field(
        ...,
        min_length=1,
        max_length=5000
    )
    # content: Stores the actual message.


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=5000
    )

    # history: Holds previous conversation messages.
    history: list[ChatMessage] = Field( 
        default_factory=list,
        max_length=20
    )
    # max_length=20: Limits the number of previous messages accepted in one request.


class ChatResponse(BaseModel):
    response: str
