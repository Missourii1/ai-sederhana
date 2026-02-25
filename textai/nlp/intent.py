import re

def detect_intent(text: str):
    text = text.lower()

    if any(k in text for k in ["buka", "jalankan", "open"]):
        return "open_app"

    if any(k in text for k in ["volume", "suara"]):
        return "set_volume"

    if "mute" in text:
        return "mute"

    if "unmute" in text:
        return "unmute"

    return None
