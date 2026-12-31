# CSV-JSON-XML Converter
**Student:** Mohammad Hasnain Imranbhai Vahora  
**Enrollment No.:** 12401020801047  
**Type:** Python Data Conversion (Python 3.10+, Tkinter)

## Objective and features
A desktop app for all six conversions between CSV, JSON and XML, with file
validation, table preview, loss warnings and safe saving.

## Run (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python main.py
Tests: `python -m unittest discover -s tests -t .`

## Use
1. Select Input File (the format comes from the extension; you can change it).
2. Set delimiter or encoding if needed, then Preview Data.
3. Choose the output format and settings.
4. Convert File, read any warnings, then choose where to save.

## Structure and data flow
file -> reader -> list of dictionaries -> warnings -> writer -> output file

- `converter/`: one handler per format, the engine, and validators
- `gui/main_window.py`: the interface
- `samples/`, `tests/`, `output/`

## Conversion rules
- CSV values are always text. No type guessing.
- JSON: an array of objects becomes records; one object is one record; plain
  values go in a `value` field.
- CSV output and preview: nested objects use dot names (`address.city`); lists
  are stored as JSON text.
- XML input: children of the root are records. If all children are simple, the
  root is one record.
- XML attributes use `@`; text beside attributes or children is `#text`;
  repeated tags become lists; empty elements are empty strings.
- XML output: root and record names are set in the app; invalid tag names are
  changed and reported.

## Limitations
- Round trips may not restore types, null, nesting (through CSV) or one-item lists.
- XML comments and the original root/record names are not kept.
- XML encoding is taken from the file itself.
- The whole file is loaded into memory, so very large files may be slow.

## Common errors
- "Wrong encoding": pick another input encoding.
- Only one column in preview: choose the correct CSV delimiter, preview again.
- "Permission denied": close the file in Excel, or save to another folder.
