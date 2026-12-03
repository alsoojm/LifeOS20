"""Print the text of a PDF, Word, Excel or PowerPoint file so it can be read
before it is classified.

Usage: python extract.py <file>
Optional dependencies: pypdf, python-docx, openpyxl, python-pptx
"""
import sys
from pathlib import Path


def extract(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader
        return "\n".join(p.extract_text() or "" for p in PdfReader(str(path)).pages)
    if ext == ".docx":
        import docx
        return "\n".join(p.text for p in docx.Document(str(path)).paragraphs)
    if ext == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
        return "\n".join(
            "\t".join("" if c is None else str(c) for c in row)
            for ws in wb.worksheets for row in ws.iter_rows(values_only=True)
        )
    if ext == ".pptx":
        from pptx import Presentation
        return "\n".join(
            sh.text_frame.text for s in Presentation(str(path)).slides
            for sh in s.shapes if sh.has_text_frame
        )
    if ext in {".txt", ".md", ".csv"}:
        return path.read_text(encoding="utf-8", errors="replace")
    raise SystemExit(f"Unsupported type: {ext}. Open it in its app or view it as an image.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(extract(Path(sys.argv[1])))
