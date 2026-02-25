import customtkinter as ctk
from router import route

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("TextAI Assistant")
app.geometry("420x300")

log = ctk.CTkTextbox(app)
log.pack(expand=True, fill="both", padx=10, pady=10)

entry = ctk.CTkEntry(app, placeholder_text="Ketik perintah...")
entry.pack(fill="x", padx=10)

def submit():
    cmd = entry.get()
    entry.delete(0, "end")
    log.insert("end", f"> {cmd}\n")
    route(cmd)

btn = ctk.CTkButton(app, text="Jalankan", command=submit)
btn.pack(pady=8)

app.mainloop()
