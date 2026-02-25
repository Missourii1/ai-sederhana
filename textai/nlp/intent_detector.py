from nlp.intents import INTENTS

def detect_intent(text):
    for intent, keywords in INTENTS.items():
        for kw in keywords:
            if kw in text:
                return intent
    return "unknown"
