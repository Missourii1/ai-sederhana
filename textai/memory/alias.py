import json
import os

ALIAS_FILE = os.path.join(os.path.dirname(__file__), "alias.json")

def resolve_alias(name: str) -> str:
    if not os.path.exists(ALIAS_FILE):
        return name

    with open(ALIAS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get(name, name)
