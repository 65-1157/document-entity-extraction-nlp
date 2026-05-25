from pathlib import Path


def load_text_file(file_path: str | Path) -> str:
    """
    Load a single text file and return its content as a string.

    Parameters
    ----------
    file_path : str | Path
        Path to the text file.

    Returns
    -------
    str
        File content.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.suffix.lower() != ".txt":
        raise ValueError(f"Only .txt files are supported. Received: {file_path.suffix}")

    return file_path.read_text(encoding="utf-8")


def load_texts_from_folder(folder_path: str | Path) -> list[dict]:
    """
    Load all .txt files from a folder.

    Parameters
    ----------
    folder_path : str | Path
        Folder containing raw text documents.

    Returns
    -------
    list[dict]
        List of dictionaries with document name, path, and text.
    """
    folder_path = Path(folder_path)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    documents = []

    for file_path in sorted(folder_path.glob("*.txt")):
        documents.append(
            {
                "document_name": file_path.name,
                "document_path": str(file_path),
                "text": load_text_file(file_path),
            }
        )

    return documents
