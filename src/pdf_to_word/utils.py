from collections.abc import Sequence
from pathlib import Path

import pymupdf
from pdf2docx import Converter


def convert_pdf(input_file: Path, output_file: Path) -> None:
    converter = Converter(str(input_file))
    try:
        converter.convert(str(output_file))
    finally:
        converter.close()


def merge_pdfs(input_files: Sequence[Path], output_file: Path) -> None:
    if not input_files:
        raise ValueError("at least one input PDF is required")

    output_path = output_file.resolve()
    if any(input_file.resolve() == output_path for input_file in input_files):
        raise ValueError("output file must be different from every input PDF")

    with pymupdf.open() as merged:
        for input_file in input_files:
            with pymupdf.open(input_file) as source:
                merged.insert_pdf(source)
        merged.save(output_file)
