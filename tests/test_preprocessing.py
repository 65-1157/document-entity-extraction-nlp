from src.preprocessing import normalize_whitespace, remove_extra_symbols, preprocess_text


def test_normalize_whitespace_removes_extra_spaces_and_line_breaks():
    text = "This   is   a\n\nsample\ttext."

    result = normalize_whitespace(text)

    assert result == "This is a sample text."


def test_remove_extra_symbols_reduces_repeated_symbols():
    text = "Contract ----- approved ___ final version...."

    result = remove_extra_symbols(text)

    assert result == "Contract - approved _ final version..."


def test_preprocess_text_returns_clean_text():
    text = "  Acme   Corporation\n\nsigned ----- the contract....  "

    result = preprocess_text(text)

    assert result == "Acme Corporation signed - the contract..."


def test_preprocess_text_rejects_non_string_input():
    try:
        preprocess_text(123)
        assert False
    except TypeError:
        assert True
