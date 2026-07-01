from fastapi import APIRouter
from app.memory.session import get_history

router = APIRouter()


@router.get("/chat/history/{session_id}")
def get_chat_history(session_id: str):

    return {
        "session_id": session_id,
        "history": get_history(session_id)
    }