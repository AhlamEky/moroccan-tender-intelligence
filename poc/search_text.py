import sys
import json
import re
import unicodedata
from pathlib import Path

def normalize(s):
    s = s.replace("’", "'").replace("\u00a0", " ")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).lower()

# Usage : python poc/search_text.py "penalite"
keyword = normalize(sys.argv[1])
total = 0
for path in sorted(Path("data/processed").glob("*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for p in data["pages"]:
        text = normalize(p["text"])
        n = text.count(keyword)
        if n:
            total += n
            i = text.index(keyword)
            print(f"{path.name} page {p['page']} ({n}x): ...{text[max(0, i-60):i+80]}...")
print(f"Total : {total}" if total else "Aucun résultat")