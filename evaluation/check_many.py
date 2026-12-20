import sys
import json
import re
from pathlib import Path

def normalize(s):
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("\u00a0", " ").replace("\u202f", " ")
    s = s.replace("\\", "/")
    return re.sub(r"\s+", " ", s).lower()

# Usage : python evaluation/check_many.py "poc/results/ocr_bdp_rot*.txt" evaluation/facts_bdp.json
pattern = sys.argv[1]
with open(sys.argv[2], encoding="utf-8") as f:
    facts = json.load(f)

folder = Path(pattern).parent
for path in sorted(folder.glob(Path(pattern).name)):
    text = normalize(path.read_text(encoding="utf-8"))
    missing = [k for k, v in facts.items() if normalize(v) not in text]
    score = len(facts) - len(missing)
    print(f"{path.name}: {score}/{len(facts)}   manque: {', '.join(missing) or '-'}")