# PDF to Word

Put PDF files in `pdfs/`, then run the converter from the project directory:

```bash
uv run pdf-to-word
```

Converted `.docx` files are saved in `words/`. You can choose different
directories with `--input-dir` and `--output-dir`. The command can also be run
as `uv run python -m pdf_to_word`.