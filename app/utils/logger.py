import json
from datetime import datetime
import time
import os

LOG_FILE = "logs/app.log"

# ensure logs folder exists
os.makedirs("logs", exist_ok=True)


def log_event(query, intent, tools, response, start_time):
    end_time = time.time()

    log_data = {
        "timestamp": str(datetime.now()),
        "query": query,
        "intent": intent,
        "tools": tools,
        "execution_time_ms": round((end_time - start_time) * 1000, 2),
        "response": response
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_data) + "\n")