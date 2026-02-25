WAKE_WORDS = ["halo asisten", "hey ai"]

def detect_wake(text):
    text = text.lower()
    return any(w in text for w in WAKE_WORDS)
