import pymupdf
from pathlib import Path

PDF_DIR = Path("data/raw_pdfs")

pdfs = sorted(PDF_DIR.glob("*.pdf"))
print(f"{len(pdfs)} PDF trouvés dans {PDF_DIR}")

for pdf in pdfs:
    doc = pymupdf.open(pdf)
    total_chars = 0
    empty_pages = 0
    for page in doc:
        n = len(page.get_text().strip())
        total_chars += n
        if n < 50:
            empty_pages += 1
    print(f"{pdf.name}: {len(doc)} pages, "
          f"{total_chars} caractères, "
          f"{empty_pages} pages vides/quasi vides")