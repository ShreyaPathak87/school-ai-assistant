sessions = {}

def set_student(session_id, student_id):
    sessions[session_id] = {
        "student_id": student_id,
        "history": []
    }

def get_student(session_id):
    return sessions.get(session_id, {}).get("student_id")

def add_message(session_id, message):
    if session_id in sessions:
        sessions[session_id]["history"].append(message)

def get_history(session_id):
    return sessions.get(session_id, {}).get("history", [])