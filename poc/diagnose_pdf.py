# test pour EST CEQUE J'AI BESOIN D4UTILISER OCR
import sys
import pymupdf

# Usage : python poc/diagnose_pdf.py data/raw_pdfs/fichier.pdf 1
doc = pymupdf.open(sys.argv[1])
page = doc[int(sys.argv[2]) - 1]

print("Taille de la page :", page.rect)
print("Images sur la page :", len(page.get_images(full=True)))
print("Polices utilisées :", page.get_fonts())
print("Caractères de texte :", len(page.get_text().strip()))
print("Blocs de dessin vectoriel :", len(page.get_drawings()))