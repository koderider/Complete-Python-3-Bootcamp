# 15 · PDFs and Spreadsheets (CSV)

> **Original notebooks & sample files:** [`15-PDFs-and-Spreadsheets/`](../15-PDFs-and-Spreadsheets/)
> [Index](README.md) · **Previous:** [14 · Images](14-working-with-images.md) · **Next:** [16 · Email](16-emailing-with-python.md)

The course covers two everyday file types: **CSV** (built-in `csv` module) and **PDF** (the `pypdf` library). Despite the section's name, its "spreadsheets" are CSV files. For real Excel files, see [beyond CSV](#beyond-csv-excel-and-dataframes).

## CSV with the `csv` module

```mermaid
flowchart LR
    F["example.csv"] -->|"open(newline='', encoding=...)"| R["csv.reader → lists<br/>csv.DictReader → dicts"]
    R --> P["process rows"]
    P --> W["csv.writer / DictWriter"] -->|"open('w', newline='')"| O["output.csv"]
```

```python
import csv
import tempfile
from pathlib import Path

path = Path(tempfile.mkdtemp()) / "people.csv"

# Write: newline="" stops blank lines appearing between rows on Windows
with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "email"])
    writer.writerows([[1, "Ada", "ada@example.com"], [2, "Alan", "alan@example.com"]])

# Read as lists
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
assert rows[0] == ["id", "name", "email"] and rows[1][1] == "Ada"   # every value is a str

# Read as dicts: usually nicer, because you refer to columns by name
with open(path, newline="", encoding="utf-8") as f:
    emails = [row["email"] for row in csv.DictReader(f)]
assert emails == ["ada@example.com", "alan@example.com"]

# Append with DictWriter
with open(path, "a", newline="", encoding="utf-8") as f:
    csv.DictWriter(f, fieldnames=["id", "name", "email"]).writerow(
        {"id": 3, "name": "Grace", "email": "grace@example.com"})
assert len(path.read_text(encoding="utf-8").splitlines()) == 4
```

| Gotcha | Fix |
|---|---|
| `UnicodeDecodeError` when reading | the file isn't UTF-8: try `encoding="utf-8-sig"` (Excel exports) or `"latin-1"`. The course shows this |
| blank lines between rows (Windows) | `newline=""` in `open()` |
| numbers come back as strings | convert explicitly: `int(row["id"])` |
| commas inside values | the `csv` module handles quoting. Never `line.split(",")` |

## PDFs with `pypdf`

```bash
pip install pypdf
```

> **Naming history:** older tutorials use `PyPDF2`. It was merged back into **`pypdf`** (2022), which is what the current course and this note use. The API also changed: `PdfFileReader` became `PdfReader`, `getPage(n)` became `pages[n]`, and `extractText()` became `extract_text()`.

```python
from io import BytesIO
from pypdf import PdfReader, PdfWriter

# Build a 3-page PDF in memory so the example runs anywhere
writer = PdfWriter()
for _ in range(3):
    writer.add_blank_page(width=612, height=792)        # US Letter, in points
buffer = BytesIO()
writer.write(buffer)

reader = PdfReader(BytesIO(buffer.getvalue()))           # real use: PdfReader("file.pdf")
assert len(reader.pages) == 3
first_page_text = reader.pages[0].extract_text()         # "" here, because the pages are blank

# Copy selected pages into a new file (e.g. split out page 1)
out = PdfWriter()
out.add_page(reader.pages[0])
assert len(out.pages) == 1
```

```py
# Extract all the text from a real PDF
reader = PdfReader("15-PDFs-and-Spreadsheets/Working_Business_Proposal.pdf")
text = "\n".join(page.extract_text() for page in reader.pages)

# Merge several PDFs
writer = PdfWriter()
for name in ["a.pdf", "b.pdf"]:
    writer.append(name)
writer.write("merged.pdf")
```

> **Limits to know:** `pypdf` reads text that's stored as text. **Scanned PDFs are images**, so they need OCR (e.g. `pytesseract`). Tables lose their structure when extracted; try `pdfplumber` or `camelot` for those. To **create** PDFs from scratch, use `reportlab` or `fpdf2`.

## The course puzzle, explained (no spoilers)

```mermaid
flowchart LR
    C["CSV file<br/>(a hidden link spread<br/>across its rows)"] -->|"csv.reader + index logic"| L["Google Drive link"]
    L -->|"download"| P["PDF"]
    P -->|"pypdf extract_text + regex"| N["phone number"]
```

The skills: reading a CSV row by row, building a string from specific positions, extracting PDF text, and regex matching (see [12 · Advanced modules](12-advanced-modules.md#regular-expressions)).

## Beyond CSV: Excel and dataframes

| Need | Tool |
|---|---|
| read or write `.xlsx` cell by cell, with formatting | `openpyxl` |
| analyse tabular data | `pandas` (`pd.read_csv`, `pd.read_excel`) or **Polars** (faster) |
| run SQL over CSV/Parquet files directly | **DuckDB** (`duckdb.sql("select * from 'file.csv'")`) |
| Google Sheets | the `gspread` library |
