import re

def normalize(text):
    return text.lower().strip()


def detect_intent(text):
    if any(k in text for k in ["volume", "suara"]):
        return "volume"

    if any(k in text for k in ["mute", "diam"]):
        return "mute"

    if any(k in text for k in ["unmute", "hidupkan"]):
        return "unmute"

    if any(k in text for k in ["buka", "open", "jalankan"]):
        return "open"

    if any(k in text for k in ["lagi", "ulang"]):
        return "repeat"

    if any(k in text for k in ["tutup"]):
        return "close"

    if text in ["exit", "keluar"]:
        return "exit"

    return "unknown"


def extract_number(text):
    m = re.search(r'\b(\d{1,3})\b', text)
    return int(m.group()) if m else None


def extract_target(text):
    STOP = ["buka", "open", "jalankan", "lagi", "ulang"]
    words = [w for w in text.split() if w not in STOP]
    return " ".join(words)
