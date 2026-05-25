import re


def normalize_whitespace(text: str) -> str:
    """
    Replace multiple spaces, tabs, and line breaks with a single space.
    """
    return re.sub(r"\s+", " ", text).strip()


def remove_extra_symbols(text: str) -> str:
    """
    Remove repeated special symbols while preserving common punctuation.
    """
    text = re.sub(r"[_]{2,}", "_", text)
    text = re.sub(r"[-]{2,}", "-", text)
    text = re.sub(r"[.]{3,}", "...", text)
    return text


def preprocess_text(text: str) -> str:
    """
    Apply the full preprocessing routine to a text string.
    """
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    text = normalize_whitespace(text)
    text = remove_extra_symbols(text)

    return text
