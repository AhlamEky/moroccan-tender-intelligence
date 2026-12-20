import sys
import io
import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Usage : python poc/ocr_test.py fichier.pdf 1 fra sortie.txt
pdf_path = sys.argv[1]
page_number = int(sys.argv[2])
lang = sys.argv[3] if len(sys.argv) > 3 else "fra"
out_path = sys.argv[4] if len(sys.argv) > 4 else None

doc = pymupdf.open(pdf_path)
page = doc[page_number - 1]
pix = page.get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72))
img = Image.open(io.BytesIO(pix.tobytes("png")))

text = pytesseract.image_to_string(img, lang=lang)

if out_path:
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Écrit dans {out_path}")
else:
    print(text)