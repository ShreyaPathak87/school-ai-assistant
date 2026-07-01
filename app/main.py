from fastapi import FastAPI
from app.api.attendance import router as attendance_router
from app.api.marks import router as marks_router
from app.api.fees import router as fees_router
from app.api.homework import router as homework_router
from app.api.timetable import router as timetable_router
from app.api.chat import router as chat_router
from app.api.history import router as history_router
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
app = FastAPI(title="School AI Assistant")

app.include_router(attendance_router)
app.include_router(marks_router)
app.include_router(fees_router)
app.include_router(homework_router)
app.include_router(timetable_router)
app.include_router(chat_router)
app.include_router(history_router)


@app.get("/")
def home():
    return {
        "message": "School AI Assistant Running Successfully 🚀"
    }

