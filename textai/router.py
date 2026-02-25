from nlp.intent import detect_intent
from nlp.entities import extract_number, extract_app_name
from nlp.autocorrect import autocorrect
from memory.remember import remember_app, resolve
from app_cache import get_all_app_names

def route(text):
    intent = detect_intent(text)
    apps = get_all_app_names()

    if not apps:
        print("❌ Aplikasi tidak dikenali")
        return None, None

    if intent == "open_app":
        raw = extract_app_name(text)
        raw = resolve(raw)

        fixed = autocorrect(raw, apps)
        if raw != fixed:
            remember_app(raw, fixed)

        return ("open_app", fixed)

    if intent == "set_volume":
        return ("set_volume", extract_number(text))

    return (None, None)
