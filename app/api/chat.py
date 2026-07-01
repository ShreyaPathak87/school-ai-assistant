import time
import re
from fastapi import APIRouter

from app.agents.planner import plan_query
from app.agents.executor import execute_plan
from app.memory.session import set_student, get_student, add_message
from app.utils.logger import log_event

router = APIRouter()


@router.post("/chat")
def chat(payload: dict):

    start_time = time.time()

    message = payload.get("message")
    session_id = payload.get("session_id", "default")

    if not message:
        return {"error": "Empty message"}

    add_message(session_id, message)

    # extract student id
    match = re.search(r"\b\d{3,6}\b", message)

    if match:
        set_student(session_id, int(match.group()))

    student_id = get_student(session_id)

    if not student_id:
        return {"message": "Please provide student ID first"}

    # 🧠 AI planning
    plan = plan_query(message)

    # ⚙️ execution
    result = execute_plan(plan, student_id)

    final_response = result["final_response"]

    # 📊 logging
    log_event(
        query=message,
        intent=plan.get("intent"),
        tools=plan.get("steps"),
        response=final_response,
        start_time=start_time
    )

    return {
        "intent": plan.get("intent"),
        "plan": plan,
        "response": final_response,
        "status": "success"
    }