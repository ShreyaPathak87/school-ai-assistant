from fastapi import APIRouter, HTTPException
from app.tools.fees_tool import get_fees

router = APIRouter()


@router.get("/fees/{student_id}")
def fees(student_id: int):
    data = get_fees(student_id)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return data