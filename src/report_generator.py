from pathlib import Path

import pandas as pd


def generate_entity_report(
    entities_df: pd.DataFrame,
    output_file: str | Path = "reports/entity_extraction_report.md",
) -> None:
    """
    Generate a simple Markdown report from extracted entities.

    Parameters
    ----------
    entities_df : pd.DataFrame
        DataFrame containing extracted entities.
    output_file : str | Path
        Path where the Markdown report will be saved.
    """
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    total_entities = len(entities_df)

    if entities_df.empty:
        report = "# Entity Extraction Report\n\nNo entities were extracted.\n"
        output_file.write_text(report, encoding="utf-8")
        return

    entities_by_label = (
        entities_df["entity_label"]
        .value_counts()
        .reset_index()
    )
    entities_by_label.columns = ["entity_label", "count"]

    entities_by_document = (
        entities_df["document_name"]
        .value_counts()
        .reset_index()
    )
    entities_by_document.columns = ["document_name", "count"]

    top_entities = (
        entities_df["entity_text"]
        .value_counts()
        .head(10)
        .reset_index()
    )
    top_entities.columns = ["entity_text", "count"]

    report = "# Entity Extraction Report\n\n"

    report += "## Summary\n\n"
    report += f"- Total extracted entities: {total_entities}\n"
    report += f"- Total processed documents: {entities_df['document_name'].nunique()}\n"
    report += f"- Total entity labels: {entities_df['entity_label'].nunique()}\n\n"

    report += "## Entities by Label\n\n"
    report += entities_by_label.to_markdown(index=False)
    report += "\n\n"

    report += "## Entities by Document\n\n"
    report += entities_by_document.to_markdown(index=False)
    report += "\n\n"

    report += "## Top Extracted Entity Texts\n\n"
    report += top_entities.to_markdown(index=False)
    report += "\n"

    output_file.write_text(report, encoding="utf-8")
