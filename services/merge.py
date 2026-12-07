
from pathlib import Path

from pypdf import PdfWriter


def process(
    input_dir: Path,
    output_dir: Path,
    settings: dict
) -> None:
    """Merge all PDF files in the input directory."""

    output_filename = settings.get(
        "output_filename",
        "merged.pdf"
    )

    delete_processed = settings.get(
        "delete_processed",
        False
    )

    output_path = output_dir / output_filename
    temp_path = output_dir / f".{output_filename}.tmp"

    # Find PDF files
    pdf_files = sorted(
        (
            file
            for file in input_dir.iterdir()
            if file.is_file()
            and file.suffix.lower() == ".pdf"
            and not file.name.startswith("~$")
        ),
        key=lambda file: file.name.lower()
    )

    if not pdf_files:
        print("No PDF files found in input folder.")
        return

    writer = PdfWriter()

    try:
        # Append each PDF
        for pdf_file in pdf_files:
            print(f"Adding: {pdf_file.name}")
            writer.append(str(pdf_file))

        # Write to temporary file first
        with temp_path.open("wb") as output_file:
            writer.write(output_file)

        # Replace final output only after successful writing
        temp_path.replace(output_path)

        print(f"\nMerge completed: {output_path.name}")
        print(f"Files merged: {len(pdf_files)}")

    except Exception as error:
        print(f"\nMerge failed: {error}")
        raise

    finally:
        writer.close()

        # Clean up temporary file if necessary
        if temp_path.exists():
            temp_path.unlink()

    # Delete source files only after successful merge
    if delete_processed:
        for pdf_file in pdf_files:
            pdf_file.unlink()

        print("Processed input files deleted.")
