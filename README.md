# PDF to Word

Put PDF files in `pdfs/`, then run the converter from the project directory:

```bash
uv run pdf-to-word
```

Converted `.docx` files are saved in `words/`. You can choose different
directories with `--input-dir` and `--output-dir`. The command can also be run
as `uv run python -m pdf_to_word`.

To merge the PDFs in the input directory, in sorted filename order, run:

```bash
uv run pdf-to-word --merge
```

The merged PDF is saved as `merged_pdfs/merged.pdf` in the project directory.
Choose another location with `--merge-output`, and choose another input
directory with `--input-dir`.