import sys
import io
import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Usage : python poc/ocr_rotation_test.py fichier.pdf 1
doc = pymupdf.open(sys.argv[1])
page = doc[int(sys.argv[2]) - 1]
print("Rotation déclarée de la page :", page.rotation)

pix = page.get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72))
img = Image.open(io.BytesIO(pix.tobytes("png")))

for angle in (0, 90, 270):
    rotated = img.rotate(angle, expand=True)
    for psm in (3, 6):
        text = pytesseract.image_to_string(
            rotated, lang="fra", config=f"--psm {psm}")
        out = f"poc/results/ocr_bdp_rot{angle}_psm{psm}.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"rotation {angle:>3}, psm {psm} : {len(text)} caractères -> {out}")