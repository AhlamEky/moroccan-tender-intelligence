import json
import re
import sys
import unicodedata
import numpy as np
from rank_bm25 import BM25Okapi

def tokenize(s):
    s = unicodedata.normalize("NFD", s.lower().replace("’", "'"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)

# Usage : python src/inspect_hybrid.py data/processed/chunks_800.json q11
chunks = json.load(open(sys.argv[1], encoding="utf-8"))
qs = {q["id"]: q for q in json.load(open("evaluation/questions.json", encoding="utf-8"))}
q = qs[sys.argv[2]]

bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])
scores = np.array(bm25.get_scores(tokenize(q["question"])))

gold = {(q["document"], q["page"])}
for src in q.get("autres_sources", []):
    gold.add((src["document"], src["page"]))

print("QUESTION :", q["question"])
print("ATTENDU  :", sorted(gold))
for rank, j in enumerate(np.argsort(-scores)[:5], start=1):
    c = chunks[j]
    print(f"\n#{rank} {c['document']} p.{c['page']} score={scores[j]:.2f}")
    print(c["text"][:250])
for rank, j in enumerate(np.argsort(-scores), start=1):
    if (chunks[j]["document"], chunks[j]["page"]) in gold:
        print(f"\nBON PASSAGE : rang {rank}, score={scores[j]:.2f}")
        print(chunks[j]["text"][:300])
        break