
from pathlib import Path

from docx2pdf import convert


# Project directories
BASE_DIR = Path(__file__).resolve().parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def create_directories() -> None:
    """Create input and output folders if they do not exist."""
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)


def convert_documents() -> None:
    """Convert all DOCX files from input to output."""

    documents = sorted(
        file
        for file in INPUT_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() == ".docx"
        and not file.name.startswith("~$")
    )

    if not documents:
        print("No Word documents found in the input folder.")
        return

    successful = 0
    failed = 0

    for document in documents:
        pdf_path = OUTPUT_DIR / f"{document.stem}.pdf"

        print(f"Converting: {document.name}")

        try:
            convert(str(document), str(pdf_path))

            print(f"Completed: {pdf_path.name}")
            successful += 1

             # Delete the source document after successful conversion
            document.unlink()
            print(f"Deleted input: {document.name}")

        except Exception as error:
            print(f"Failed: {document.name}")
            print(f"Reason: {error}")
            failed += 1

    print("\nConversion Summary")
    print("----------------")
    print(f"Successful: {successful}")
    print(f"Failed:     {failed}")


def main() -> None:
    create_directories()
    convert_documents()


if __name__ == "__main__":
    main()
