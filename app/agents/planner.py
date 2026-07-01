import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def plan_query(message: str):
    prompt = f"""
You are an AI planner for a School ERP system.

Available tools:
- attendance
- marks
- fees
- homework
- timetable
- recommendation

Return ONLY valid JSON in exactly this format:

{{
    "intent": "Get student marks",
    "steps": ["marks"],
    "reason": "User wants marks."
}}

User Query:
{message}
"""

    response = model.generate_content(
        prompt,
        generation_config={
            "response_mime_type": "application/json"
        }
    )

    text = response.text.strip()

    print("RAW RESPONSE:")
    print(text)

    try:
        plan = json.loads(text)

        # Ensure required keys exist
        return {
            "intent": plan.get("intent", "unknown"),
            "steps": plan.get("steps", []),
            "reason": plan.get("reason", "")
        }

    except json.JSONDecodeError:
        return {
            "intent": "unknown",
            "steps": [],
            "reason": "Gemini returned invalid JSON.",
            "raw": text
        }