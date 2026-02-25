import subprocess
import re

def scan_apps():
    cmd = [
        "powershell",
        "-NoProfile",
        "-Command",
        "Get-StartApps | Select Name, AppID | ConvertTo-Json"
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"   # ⬅️ penting
    )

    data = result.stdout
    if not data.strip():
        return {}

    import json
    apps_json = json.loads(data)

    apps = {}
    for app in apps_json:
        name = app.get("Name", "").lower()
        appid = app.get("AppID", "")
        if name and appid:
            apps[name] = appid

    return apps
