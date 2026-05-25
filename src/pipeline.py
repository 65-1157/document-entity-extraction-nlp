from pathlib import Path

import pandas as pd

from src.text_loader import load_texts_from_folder
from src.preprocessing import preprocess_text
from src.entity_extractor import load_nlp_model, extract_entities
from src.report_generator import generate_entity_report


def run_pipeline(
    input_folder: str | Path = "data/raw",
    output_file: str | Path = "data/processed/entities.csv",
    report_file: str | Path = "reports/entity_extraction_report.md",
    model_name: str = "en_core_web_sm",
) -> pd.DataFrame:
    """
    Run the full NLP entity extraction pipeline.

    Parameters
    ----------
    input_folder : str | Path
        Folder containing raw .txt documents.
    output_file : str | Path
        CSV file where extracted entities will be saved.
    report_file : str | Path
        Markdown report file generated from the extracted entities.
    model_name : str
        spaCy model name.

    Returns
    -------
    pd.DataFrame
        DataFrame with extracted entities.
    """
    input_folder = Path(input_folder)
    output_file = Path(output_file)

    documents = load_texts_from_folder(input_folder)
    nlp = load_nlp_model(model_name)

    all_entities = []

    for document in documents:
        document_name = document["document_name"]
        raw_text = document["text"]

        clean_text = preprocess_text(raw_text)
        entities = extract_entities(clean_text, nlp=nlp)

        for entity in entities:
            all_entities.append(
                {
                    "document_name": document_name,
                    "entity_text": entity["entity_text"],
                    "entity_label": entity["entity_label"],
                    "start_char": entity["start_char"],
                    "end_char": entity["end_char"],
                }
            )

    result_df = pd.DataFrame(
        all_entities,
        columns=[
            "document_name",
            "entity_text",
            "entity_label",
            "start_char",
            "end_char",
        ],
    )

    output_file.parent.mkdir(parents=True, exist_ok=True)
    result_df.to_csv(output_file, index=False)

    generate_entity_report(result_df, report_file)

    return result_df
