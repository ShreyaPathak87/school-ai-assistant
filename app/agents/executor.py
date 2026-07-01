from app.tools.attendance_tool import get_attendance
from app.tools.marks_tool import get_marks
from app.tools.homework_tool import get_homework
from app.tools.fees_tool import get_fees
from app.tools.timetable_tool import get_timetable


def execute_plan(plan, student_id):
    result = {}

    steps = plan.get("steps", [])

    # normalize steps safely
    if isinstance(steps, str):
        steps = [s.strip() for s in steps.split(",")]

    if steps is None:
        steps = []

    for step in steps:

        if step == "attendance":
            result["attendance"] = get_attendance(student_id)

        elif step == "marks":
            result["marks"] = get_marks(student_id)

        elif step == "homework":
            result["homework"] = get_homework(student_id)

        elif step == "fees":
            result["fees"] = get_fees(student_id)

        elif step == "recommendation":
            result["recommendation"] = get_recommendations(student_id)

        elif step == "timetable":
            result["timetable"] = get_timetable(student_id)

    return {
        "final_response": result
    }