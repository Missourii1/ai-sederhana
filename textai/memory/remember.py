import json, os

FILE = "memory/aliases.json"

def load():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def save(data):
    os.makedirs("memory", exist_ok=True)
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def remember_app(wrong, correct):
    data = load()
    data[wrong] = correct
    save(data)

def resolve(name):
    return load().get(name, name)
