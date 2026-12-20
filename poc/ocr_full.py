import sys
import io
import json
import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Usage : python poc/ocr_full.py fichier.pdf fra sortie.json
pdf_path = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "fra"
out_path = sys.argv[3] if len(sys.argv) > 3 else None

doc = pymupdf.open(pdf_path)
pages = []

for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72))
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    text = pytesseract.image_to_string(img, lang=lang)
    pages.append({"page": i, "text": text})
    print(f"Page {i}/{len(doc)} : {len(text)} caractères")

if out_path:
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"source": pdf_path, "lang": lang, "pages": pages},
                  f, ensure_ascii=False, indent=2)
    print(f"Écrit dans {out_path}")