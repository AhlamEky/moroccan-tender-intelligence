import sys
import pymupdf

# Usage : python poc/show_page.py fichier.pdf 1 sortie.txt
pdf_path = sys.argv[1]
page_number = int(sys.argv[2])  # numéro de page, à partir de 1
out_path = sys.argv[3] if len(sys.argv) > 3 else None

doc = pymupdf.open(pdf_path)
text = doc[page_number - 1].get_text()

if out_path:
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Écrit dans {out_path}")
else:
    print(text)

'''import sys
import pymupdf

# Usage : python poc/show_page.py data/raw_pdfs/fichier.pdf 3
pdf_path = sys.argv[1]
page_number = int(sys.argv[2])  # numéro de page, à partir de 1

doc = pymupdf.open(pdf_path)
print(doc[page_number - 1].get_text())'''