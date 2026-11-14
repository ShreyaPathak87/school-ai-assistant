# 🎓 AI School ERP Assistant

An AI-powered School ERP Assistant built using **FastAPI** and **Google Gemini** that enables students, teachers, and parents to interact with school ERP services using natural language.

The assistant understands user queries, identifies the required ERP service, executes the appropriate tool, remembers conversation context, and returns structured JSON responses.

---

# 🚀 Features

- 🤖 AI-powered intent detection using Google Gemini
- 🧠 Agent planning before tool execution
- 📚 Attendance Management
- 📝 Marks Management
- 💰 Fee Status
- 📖 Homework Tracking
- 📅 Timetable Information
- 💬 Conversation Memory
- 📜 Chat History API
- 📊 Request Logging
- ⚠ Error Handling
- 📄 Swagger API Documentation
- 🗂 Mock ERP Data using JSON

---

# 🛠 Tech Stack

- Python 3.11
- FastAPI
- Google Gemini API
- Pydantic
- JSON
- Python Dotenv
- Uvicorn

---

# 📁 Project Structure

```
school-ai-assistant/
│
├── app/
│   ├── api/
│   ├── agents/
│   ├── memory/
│   ├── services/
│   ├── tools/
│   ├── utils/
│   └── main.py
│
├── mock_data/
│   ├── attendance.json
│   ├── marks.json
│   ├── fees.json
│   ├── homework.json
│   └── timetable.json
│
├── logs/
│
├── .env
├── requirements.txt
└── README.md
```

---

# 🏗 Architecture

```
                 User
                   │
                   ▼
            FastAPI /chat API
                   │
                   ▼
        Conversation Memory
                   │
                   ▼
          Gemini AI Planner
                   │
          Generates Execution Plan
                   │
                   ▼
              Plan Executor
                   │
      ┌────────┬────────┬────────┬────────┬────────┐
      ▼        ▼        ▼        ▼        ▼
 Attendance  Marks    Fees   Homework Timetable
      │        │        │        │        │
      └────────┴────────┴────────┴────────┴────────┘
                   │
                   ▼
             Mock JSON Data
                   │
                   ▼
          Structured JSON Response
                   │
                   ▼
           Logs + Chat History
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone <[your-github-repository-url](https://github.com/ShreyaPathak87/school-ai-assistant)>
```

```
cd school-ai-assistant
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a **.env** file

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run Server

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

# 📌 API Endpoints

## POST /chat

Example Request

```json
{
  "message":"Show marks for student 101"
}
```

Example Response

```json
{
  "intent":"Get student marks",
  "response":{
    "marks":{
      "student_id":101,
      "Math":95,
      "Science":90,
      "English":88,
      "History":72
    }
  },
  "status":"success"
}
```

---

## GET /chat/history

Returns previous conversations stored in memory.

---

# 🤖 AI Workflow

1. User sends a natural language query.
2. Gemini identifies the intent.
3. Planner creates an execution plan.
4. Executor selects the correct ERP tool.
5. Tool retrieves data from mock JSON files.
6. Response is returned in structured JSON.
7. Conversation is stored in memory.
8. Request is logged.

---

# 🧪 Sample Queries

```
Show attendance for student 101

Show my marks

Which subject has the highest marks?

Have I paid my fees?

Show today's homework.

Show tomorrow's timetable.
```

---

# 📊 Logging

The application logs:

- User Query
- Identified Intent
- Selected Tool
- Execution Time
- Response
- Timestamp

---

# ⚠ Error Handling

The assistant handles:

- Empty Requests
- Invalid Student ID
- Missing Records
- Invalid Queries
- Tool Failures
- Unexpected Exceptions

---

# 📖 Future Enhancements

- Multi-step task execution
- Academic performance summary
- Smart recommendations
- Parent progress reports
- SQLite database integration
- Authentication and authorization

---

# 👩‍💻 Developed By

**Shreya B. Pathak**

AI School ERP Assistant using FastAPI and Google Gemini.
