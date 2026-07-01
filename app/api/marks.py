from fastapi import APIRouter, HTTPException
from app.tools.marks_tool import get_marks

router = APIRouter()


@router.get("/marks/{student_id}")
def marks(student_id: int):
    data = get_marks(student_id)

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return data