def generate_response(result: dict):
    text = []

    if "attendance" in result:
        att = result["attendance"]
        text.append(
            f"📊 Your attendance is {att['attendance_percentage']}%. "
            f"You have missed {att['classes_missed']} classes."
        )

    if "marks" in result:
        marks = result["marks"]
        highest_subject = max(
            ["Math", "Science", "English", "History"],
            key=lambda s: marks[s]
        )

        text.append(
            f"📚 Your highest score is in {highest_subject} with {marks[highest_subject]} marks 🏆."
        )

    if "fees" in result:
        text.append("💰 Fee status retrieved successfully.")

    if "homework" in result:
        text.append(f"📝 You have {len(result['homework'])} homework items pending.")

    if "timetable" in result:
        text.append("📅 Timetable retrieved successfully.")

    return "\n".join(text)