import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "mock_data" / "timetable.json"

def get_timetable(student_id: int):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    for student in data:
        if int(student["student_id"]) == int(student_id):
            return student

    return None