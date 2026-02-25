from app_cache import find_app
import subprocess
import os

def open_app(app_name: str):
    path = find_app(app_name)

    if not path:
        print("❌ Aplikasi tidak ditemukan")
        return

    try:
        if path.endswith(".exe"):
            subprocess.Popen(path)
        else:
            os.startfile(path)
    except Exception as e:
        print("❌ Gagal membuka aplikasi:", e)
