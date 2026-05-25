from pathlib import Path


def create_sample_documents(output_folder: str = "data/raw") -> None:
    """
    Create synthetic sample documents for local testing.

    These documents are fictional and safe to use for demonstrations.
    """
    output_path = Path(output_folder)
    output_path.mkdir(parents=True, exist_ok=True)

    documents = {
        "sample_contract.txt": """
        On January 15, 2025, Acme Corporation signed a service agreement with John Smith in New York.
        The contract value was USD 50,000 and the project deadline was March 30, 2025.
        Microsoft and Google were mentioned as possible technology partners.
        """,
        "sample_audit_note.txt": """
        On February 10, 2025, the internal audit team reviewed payments made by Global Finance Ltd.
        The review was conducted in London and involved Maria Johnson and Robert Miller.
        The estimated exposure was EUR 120,000.
        """,
        "sample_legal_summary.txt": """
        On April 5, 2025, the legal department received a notice from Bright Energy Group.
        The case was assigned to Alice Brown in São Paulo.
        The expected response date is April 25, 2025.
        """,
    }

    for filename, content in documents.items():
        file_path = output_path / filename
        file_path.write_text(content.strip(), encoding="utf-8")

    print(f"Sample documents created in: {output_path}")


if __name__ == "__main__":
    create_sample_documents()
