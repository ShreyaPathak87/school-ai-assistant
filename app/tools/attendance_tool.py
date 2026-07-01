import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "mock_data" / "attendance.json"

print("Reading from:", DATA_FILE)

def get_attendance(student_id: int):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    print("Length:", len(text))
    print("Content:", repr(text))

    students = json.loads(text)

    for student in students:
        if student["student_id"] == student_id:
            return student

    return None