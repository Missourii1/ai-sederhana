context = {}

def set_context(key, value):
    context[key] = value

def get_context(key):
    return context.get(key)
