from fastapi import APIRouter, HTTPException
from app.tools.attendance_tool import get_attendance

router = APIRouter()


@router.get("/attendance/{student_id}")
def attendance(student_id: int):
    print("API CALLED")   # 👈 Add this

    data = get_attendance(student_id)

    if not data:
        raise HTTPException(status_code=404, detail="Student not found")

    return data