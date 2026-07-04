from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chat_service import ChatService

router = APIRouter()

chat = ChatService()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def ask(request: ChatRequest):

    answer = chat.chat(request.question)

    return {
        "answer": answer
    }