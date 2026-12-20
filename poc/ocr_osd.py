import sys
import io
import pymupdf
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

doc = pymupdf.open(sys.argv[1])
page = doc[int(sys.argv[2]) - 1]
pix = page.get_pixmap(matrix=pymupdf.Matrix(300 / 72, 300 / 72))
img = Image.open(io.BytesIO(pix.tobytes("png")))
print(pytesseract.image_to_osd(img))