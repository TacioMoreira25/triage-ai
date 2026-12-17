from app.utils.text_cleaner import clean_text


def test_clean_text_removes_stopwords_and_punctuation():
    raw = "Olá! Gostaria de saber sobre o status do meu pedido, por favor."
    cleaned = clean_text(raw)
    assert "olá" in cleaned
    assert "gostaria" in cleaned
    assert "pedido" in cleaned
    assert "!" not in cleaned
    assert "," not in cleaned
    assert " de " not in f" {cleaned} "


def test_clean_text_empty_and_none():
    assert clean_text("") == ""
    assert clean_text(None) == ""
