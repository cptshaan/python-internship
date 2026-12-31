# PDF Search Engine
Local search across the PDFs in a folder (Python, Flask, PyMuPDF, SQLite FTS5).

## Run on Windows (Python 3.11+)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Use
1. Dashboard: paste the folder path, save, then index.
2. Search documents: type words, or a "quoted phrase". Open PDF jumps to the page (depends on the browser viewer).
3. Index again after adding, changing or deleting files. Only changes are processed.

Tests: `python -m unittest -v`

The database is `instance/search_engine.db`; logs are `instance/app.log`. PDFs stay where they are.
Deleted files, and files outside a newly chosen folder, are marked Missing and their text is removed.

## Common problems
- Folder not found: paste the full path from File Explorer.
- Scanned PDF: it needs OCR, which is not included.

## Not yet built
Folder Browse dialog, document details, settings and About pages, list filtering/sorting/pagination,
single-document re-index, removing only Missing entries, search shortcut bar, sample PDF script.

## Limits
Change detection uses size and modification time (no hashing). Search returns at most 500 page matches.
