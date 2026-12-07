from pathlib import Path

from pdf2docx import Converter


def convert_pdf(input_file: Path, output_file: Path) -> None:
    converter = Converter(str(input_file))
    try:
        converter.convert(str(output_file))
    finally:
        converter.close()
