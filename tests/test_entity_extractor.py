from src.entity_extractor import extract_entities, load_nlp_model


def test_extract_entities_returns_list():
    text = "John Smith works for Acme Corporation in New York."

    nlp = load_nlp_model()
    entities = extract_entities(text, nlp=nlp)

    assert isinstance(entities, list)


def test_extract_entities_detects_expected_entity_texts():
    text = "John Smith works for Acme Corporation in New York."

    nlp = load_nlp_model()
    entities = extract_entities(text, nlp=nlp)

    entity_texts = [entity["entity_text"] for entity in entities]

    assert "John Smith" in entity_texts
    assert "Acme Corporation" in entity_texts
    assert "New York" in entity_texts
