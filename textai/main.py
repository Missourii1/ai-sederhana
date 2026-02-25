from router import route
from app_launcher import open_app
from volume_control import set_volume, mute, unmute

print("Text AI siap. Ketik perintah:")

while True:
    cmd = input(">>> ").lower()
    if cmd in ["exit", "quit"]:
        break

    action, value = route(cmd)

    if action == "open_app":
        open_app(value)

    elif action == "set_volume" and value is not None:
        set_volume(value)

    elif action == "mute":
        mute()

    elif action == "unmute":
        unmute()
