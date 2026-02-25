from app_index import build_app_index

APP_CACHE = build_app_index()

def find_app(name):
    if not name:
        return None

    name = name.lower()

    # exact
    if name in APP_CACHE:
        return APP_CACHE[name]

    # fuzzy ringan
    for key in APP_CACHE:
        if name in key or key in name:
            return APP_CACHE[key]

    return None

def get_all_app_names():
    """
    Mengembalikan list nama aplikasi yang tersedia
    untuk kebutuhan NLP / autocorrect
    """
    return list(APP_CACHE.keys())
