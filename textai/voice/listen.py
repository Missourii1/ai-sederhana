import speech_recognition as sr

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as src:
        print("🎤 listening...")
        audio = r.listen(src)

    try:
        return r.recognize_google(audio, language="id-ID").lower()
    except:
        return ""
