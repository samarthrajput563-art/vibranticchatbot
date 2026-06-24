import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
MEMORY_FILE = BASE_DIR / "user_memory.json"


def load_memory():

    if not MEMORY_FILE.exists():
        return []

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(role, message):

    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    memory = load_memory()

    memory.append({
        "role": role,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=4)