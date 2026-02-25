import re

def extract_number(text):
    m = re.search(r"\d+", text)
    return int(m.group()) if m else None

def extract_app_name(text):
    stop = ["buka", "jalankan", "open", "tolong", "dong"]
    words = text.lower().split()
    return " ".join(w for w in words if w not in stop)
