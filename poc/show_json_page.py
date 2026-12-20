import sys
import json

# Usage : python poc/show_json_page.py data/processed/rc.json 9 sortie.txt
with open(sys.argv[1], encoding="utf-8") as f:
    data = json.load(f)

page = next(p for p in data["pages"] if p["page"] == int(sys.argv[2]))

if len(sys.argv) > 3:
    with open(sys.argv[3], "w", encoding="utf-8") as f:
        f.write(page["text"])
    print(f"Écrit dans {sys.argv[3]}")
else:
    print(page["text"])