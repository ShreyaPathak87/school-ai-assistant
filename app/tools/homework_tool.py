import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "mock_data" / "homework.json"


def get_homework(student_id: int):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        homework = json.load(f)

    return [h for h in homework if h["student_id"] == student_id]