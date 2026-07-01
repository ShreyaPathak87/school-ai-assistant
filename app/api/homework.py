from fastapi import APIRouter, HTTPException
from app.tools.homework_tool import get_homework

router = APIRouter()

@router.get("/homework/{student_id}")
def homework(student_id: int):
    data = get_homework(student_id)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="No homework found"
        )

    return data