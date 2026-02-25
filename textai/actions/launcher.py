import subprocess
from app_cache import find_app

def open_app(app_name):
    target = find_app(app_name)

    if not target:
        return False

    subprocess.Popen(
        ["cmd", "/c", "start", "", target],
        shell=True
    )
    return True
