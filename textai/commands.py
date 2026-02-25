from volume_control import set_volume, mute, unmute
from app_launcher import open_app
from nlp import extract_intent, extract_volume, extract_app


def process_command(text):
    intent = extract_intent(text)

    if intent == "set_volume":
        vol = extract_volume(text)
        if vol is not None:
            set_volume(vol)
        else:
            print("❌ Sebutkan angka volume (0–100)")
        return

    if intent == "mute":
        mute()
        return

    if intent == "unmute":
        unmute()
        return

    if intent == "open_app":
        app = extract_app(text)
        if app:
            open_app(app)
        else:
            print("❌ Aplikasi tidak dikenali")
        return

    if intent == "exit":
        print("👋 Sampai jumpa")
        exit()

    print("🤖 Aku belum paham perintah itu")
