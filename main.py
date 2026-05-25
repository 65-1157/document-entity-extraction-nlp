from src.pipeline import run_pipeline


def main() -> None:
    """
    Main entry point for the NLP entity extraction project.
    """
    result_df = run_pipeline()

    print("NLP entity extraction pipeline finished successfully.")
    print(f"Number of extracted entities: {len(result_df)}")

    if not result_df.empty:
        print("\nSample extracted entities:")
        print(result_df.head(10).to_string(index=False))
    else:
        print("\nNo entities were extracted. Check the input documents in data/raw/.")


if __name__ == "__main__":
    main()
