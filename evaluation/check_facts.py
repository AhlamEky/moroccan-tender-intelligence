import sys
import json
import re

def normalize(s):
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("\u00a0", " ").replace("\u202f", " ")
    s = s.replace("\\", "/")
    return re.sub(r"\s+", " ", s).lower()

# Usage : python evaluation/check_facts.py texte.txt evaluation/facts.json
with open(sys.argv[1], encoding="utf-8") as f:
    text = normalize(f.read())
with open(sys.argv[2], encoding="utf-8") as f:
    facts = json.load(f)

found = 0
for name, value in facts.items():
    ok = normalize(value) in text
    found += ok
    print(f"{'OK ' if ok else 'XX '} {name}: {value}")

print(f"\n{found}/{len(facts)} faits retrouvés")