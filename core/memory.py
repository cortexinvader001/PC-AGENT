import json
import os

MEMORY_FILE = "memory.json"
MAX_MEMORY = 100

def loadMemory():
    if not os.path.exists(MEMORY_FILE):
        return []
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Memory load error:", e)
        return []

def save(userMsg, response):
    data = loadMemory()

    data.append({
        "user": userMsg,
        "response": response
    })

    data = data[-MAX_MEMORY:]

    temp_file = MEMORY_FILE + ".tmp"

    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    os.replace(temp_file, MEMORY_FILE)