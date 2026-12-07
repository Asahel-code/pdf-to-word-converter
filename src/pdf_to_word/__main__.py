import argparse
from pathlib import Path

from .utils import convert_pdf

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert PDF files to Word documents.")
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=PROJECT_ROOT / "pdfs",
        help="Directory containing PDF files (default: ./pdfs)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "words",
        help="Directory for converted Word files (default: ./words)",
    )
    args = parser.parse_args()

    if not args.input_dir.is_dir():
        parser.error(f"input directory does not exist: {args.input_dir}")

    pdf_files = sorted(args.input_dir.glob("*.pdf"))
    if not pdf_files:
        parser.error(f"no PDF files found in: {args.input_dir}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for pdf_file in pdf_files:
        output_file = args.output_dir / f"{pdf_file.stem}.docx"
        convert_pdf(pdf_file, output_file)
        print(f"Converted: {pdf_file.name} -> {output_file}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
