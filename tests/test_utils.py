import tempfile
import unittest
from pathlib import Path

import pymupdf

from pdf_to_word.utils import merge_pdfs


class MergePdfsTests(unittest.TestCase):
    def test_merges_input_pages_in_order(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            first = directory / "first.pdf"
            second = directory / "second.pdf"
            output = directory / "merged.pdf"

            for path, text in ((first, "first"), (second, "second")):
                with pymupdf.open() as document:
                    page = document.new_page()
                    page.insert_text((72, 72), text)
                    document.save(path)

            merge_pdfs([first, second], output)

            with pymupdf.open(output) as merged:
                self.assertEqual(merged.page_count, 2)
                self.assertIn("first", merged[0].get_text())
                self.assertIn("second", merged[1].get_text())

    def test_rejects_output_that_is_an_input(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source = Path(temporary_directory) / "source.pdf"
            with pymupdf.open() as document:
                document.new_page()
                document.save(source)

            with self.assertRaisesRegex(ValueError, "different from every input"):
                merge_pdfs([source], source)

    def test_rejects_empty_input(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least one input"):
            merge_pdfs([], Path("merged.pdf"))


if __name__ == "__main__":
    unittest.main()
