from app.tools.marks import get_marks
from app.tools.attendance import get_attendance

def get_recommendations(student_id):
    marks = get_marks(student_id)
    attendance = get_attendance(student_id)

    prompt = f"""
Student Marks:
{marks}

Attendance:
{attendance}

Give 3 short study recommendations.
Mention:
- Strong subjects
- Weak subjects
- Attendance advice
"""

    # Send this prompt to Gemini
    ...