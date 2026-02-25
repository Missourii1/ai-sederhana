import subprocess

def open_app(app_name: str):
    try:
        print(f"🚀 Membuka {app_name}")
        subprocess.Popen(
            ["cmd", "/c", "start", "", app_name],
            shell=True
        )
    except Exception as e:
        print("❌ Gagal membuka aplikasi:", e)
