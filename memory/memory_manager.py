import json
import os

DATA_FOLDER = "data"

def load_json(filename):
    path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(path):
        return {}

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(filename, data):
    path = os.path.join(DATA_FOLDER, filename)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# ---------- Notes ----------

def add_note(note):
    notes = load_json("notes.json")
    notes[str(len(notes)+1)] = note
    save_json("notes.json", notes)

def get_notes():
    return load_json("notes.json")

# ---------- Tasks ----------

def add_task(task):
    tasks = load_json("tasks.json")

    tasks[str(len(tasks)+1)] = {
        "task": task,
        "done": False
    }

    save_json("tasks.json", tasks)

def get_tasks():
    return load_json("tasks.json")

# ---------- Profile ----------

def save_profile(key, value):
    profile = load_json("profile.json")
    profile[key] = value
    save_json("profile.json", profile)

def get_profile(key):
    return load_json("profile.json").get(key)

# backward compatibility aliases

def remember_profile(key, value):
    return save_profile(key, value)

def recall_profile(key):
    return get_profile(key)

# ---------- History ----------

def add_history(role, text):
    history = load_json("history.json")

    history[str(len(history)+1)] = {
        "role": role,
        "text": text
    }

    save_json("history.json", history)

def get_history():
    return load_json("history.json")

# ---------- Convenience aliases ----------

def remember(key, value):
    save_profile(key, value)

def recall(key):
    return get_profile(key)