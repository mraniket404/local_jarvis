import json
import os

FILE = "memory.json"

def load_memory():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def update_memory(user, bot):
    data = load_memory()
    data.append({"user": user, "bot": bot})

    with open(FILE, "w") as f:
        json.dump(data[-5:], f, indent=2)

    return data