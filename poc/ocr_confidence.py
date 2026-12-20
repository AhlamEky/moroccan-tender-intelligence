# apres l'erreur de ne lire pas L'écriture manuelle

import sys
import io
import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Usage :
# python poc/ocr_confidence.py fichier.pdf 1 fra

if len(sys.argv) < 3:
    print("Usage : python poc/ocr_confidence.py fichier.pdf page [langue]")
    sys.exit(1)

pdf_path = sys.argv[1]
page_number = int(sys.argv[2])
lang = sys.argv[3] if len(sys.argv) > 3 else "fra"

with pymupdf.open(pdf_path) as doc:
    if page_number < 1 or page_number > len(doc):
        raise ValueError("Numéro de page invalide.")

    page = doc[page_number - 1]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72))
    img = Image.open(io.BytesIO(pix.tobytes("png")))

data = pytesseract.image_to_data(
    img,
    lang=lang,
    output_type=pytesseract.Output.DICT
)

total_words = 0
low_confidence = 0

for word, conf in zip(data["text"], data["conf"]):
    word = word.strip()
    c = float(conf)

    if word and c >= 0:
        total_words += 1

        if c < 60:
            low_confidence += 1
            print(f"{c:5.0f}  {word}")

print("\n--- Résumé ---")
print(f"Mots analysés : {total_words}")
print(f"Mots avec confiance < 60 : {low_confidence}")
