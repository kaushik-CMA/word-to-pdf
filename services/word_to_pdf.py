
from pathlib import Path

from docx2pdf import convert


def process(
    input_dir: Path,
    output_dir: Path,
    settings: dict
) -> None:
    """Convert Word documents into PDFs."""

    delete_processed = settings.get(
        "delete_processed",
        False
    )

    documents = sorted(
        (
            file
            for file in input_dir.iterdir()
            if file.is_file()
            and file.suffix.lower() == ".docx"
            and not file.name.startswith("~$")
        ),
        key=lambda file: file.name.lower()
    )

    if not documents:
        print("No Word documents found.")
        return

    successful = 0
    failed = 0

    for document in documents:
        pdf_path = output_dir / f"{document.stem}.pdf"

        print(f"Converting: {document.name}")

        try:
            convert(str(document), str(pdf_path))

            if not pdf_path.is_file() or pdf_path.stat().st_size == 0:
                raise RuntimeError("PDF output was not created properly.")

            print(f"Completed: {pdf_path.name}")
            successful += 1

            if delete_processed:
                document.unlink()
                print(f"Deleted input: {document.name}")

        except Exception as error:
            print(f"Failed: {document.name}")
            print(f"Reason: {error}")
            failed += 1

    print("\nWord-to-PDF Summary")
    print("-------------------")
    print(f"Successful: {successful}")
    print(f"Failed:     {failed}")
