from difflib import get_close_matches

def autocorrect(word, vocab):
    match = get_close_matches(word, vocab, n=1, cutoff=0.6)
    return match[0] if match else word
