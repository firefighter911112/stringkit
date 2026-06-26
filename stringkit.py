"""stringkit — kleine String-Hilfsfunktionen."""


def reverse(text):
    """Kehrt einen String um."""
    return text[::-1]


def is_palindrome(text):
    """Prüft, ob ein String ein Palindrom ist (ignoriert Groß-/Kleinschreibung und Leerzeichen)."""
    cleaned = "".join(text.lower().split())
    return cleaned == cleaned[::-1]


def word_count(text):
    """Zählt die Wörter in einem String."""
    return len(text.split())
