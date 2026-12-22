import sys
import json
import re

# Usage : python poc/list_titles.py data/processed/cps.json
with open(sys.argv[1], encoding="utf-8") as f:
    data = json.load(f)

for p in data["pages"]:
    for line in p["text"].splitlines():
        if re.match(r"\s*(article|chapitre|titre)\b", line, re.IGNORECASE):
            print(f"page {p['page']:>2}: {line.strip()[:100]}")