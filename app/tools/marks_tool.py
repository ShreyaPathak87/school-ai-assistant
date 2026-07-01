import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "mock_data" / "marks.json"

def get_marks(student_id: int):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        students = json.load(f)

    for student in students:
        if int(student["student_id"]) == int(student_id):
            return student

    return None