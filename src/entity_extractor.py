import spacy


def load_nlp_model(model_name: str = "en_core_web_sm"):
    """
    Load a spaCy NLP model.

    Parameters
    ----------
    model_name : str
        Name of the spaCy model to load.

    Returns
    -------
    spacy.language.Language
        Loaded spaCy NLP pipeline.
    """
    try:
        return spacy.load(model_name)
    except OSError as exc:
        raise OSError(
            f"spaCy model '{model_name}' is not installed. "
            f"Run: python -m spacy download {model_name}"
        ) from exc


def extract_entities(text: str, nlp=None) -> list[dict]:
    """
    Extract named entities from a text string using spaCy.

    Parameters
    ----------
    text : str
        Input text.
    nlp : optional
        Loaded spaCy model. If not provided, the default English model is loaded.

    Returns
    -------
    list[dict]
        Extracted entities with text, label, start and end positions.
    """
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if nlp is None:
        nlp = load_nlp_model()

    doc = nlp(text)

    entities = []

    for ent in doc.ents:
        entities.append(
            {
                "entity_text": ent.text,
                "entity_label": ent.label_,
                "start_char": ent.start_char,
                "end_char": ent.end_char,
            }
        )

    return entities
