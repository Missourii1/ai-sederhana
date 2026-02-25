import os
import glob

START_MENU_PATHS = [
    os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs"),
    os.path.expandvars(r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs"),
]

PROTOCOL_APPS = {
    "spotify": "spotify:",
    "settings": "ms-settings:",
    "calculator": "calculator:",
}

def build_app_index():
    index = {}

    # Scan shortcut Start Menu
    for base in START_MENU_PATHS:
        for lnk in glob.glob(f"{base}/**/*.lnk", recursive=True):
            name = os.path.splitext(os.path.basename(lnk))[0].lower()
            index[name] = lnk

    # Tambah protocol apps
    for name, proto in PROTOCOL_APPS.items():
        index[name] = proto

    return index
