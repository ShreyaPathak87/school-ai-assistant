from fastapi import APIRouter, HTTPException
from app.tools.timetable_tool import get_timetable

router = APIRouter()

@router.get("/timetable/{student_id}")
def timetable(student_id: int):
    data = get_timetable(student_id)

    if not data:
        raise HTTPException(status_code=404, detail="Student not found")

    return data