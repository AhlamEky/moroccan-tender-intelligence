import json
import re
import sys
import unicodedata
from pathlib import Path
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

MODEL = "intfloat/multilingual-e5-small"
KS = (1, 3, 5)
RRF_K = 60

def tokenize(s):
    s = unicodedata.normalize("NFD", s.lower().replace("’", "'"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)

# Usage : python src/hybrid_eval.py data/processed/chunks_800.json
chunks_path = Path(sys.argv[1])
chunks = json.load(open(chunks_path, encoding="utf-8"))
questions = json.load(open("evaluation/questions.json", encoding="utf-8"))
evaluable = [q for q in questions
             if q["type"] not in ("sans_reponse", "manuscrit") and q["page"]]

model = SentenceTransformer(MODEL)
P = model.encode(["passage: " + c["text"] for c in chunks],
                 normalize_embeddings=True, show_progress_bar=False)
Q = model.encode(["query: " + q["question"] for q in evaluable],
                 normalize_embeddings=True, show_progress_bar=False)
emb_scores = Q @ P.T

bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])

def ranks_from_scores(row):
    order = np.argsort(-row)
    r = np.empty(len(row), dtype=int)
    r[order] = np.arange(1, len(row) + 1)
    return r

def top_pages(order):
    seen, pages = set(), []
    for j in order:
        key = (chunks[j]["document"], chunks[j]["page"])
        if key not in seen:
            seen.add(key)
            pages.append(key)
        if len(pages) == max(KS):
            break
    return pages

methods = {"embeddings": {}, "bm25": {}, "hybride": {}}
hits = {m: {k: 0 for k in KS} for m in methods}
misses = {m: [] for m in methods}

for i, q in enumerate(evaluable):
    gold = {(q["document"], q["page"])}
    for src in q.get("autres_sources", []):
        gold.add((src["document"], src["page"]))
    e = emb_scores[i]
    b = np.array(bm25.get_scores(tokenize(q["question"])))
    rrf = 1 / (RRF_K + ranks_from_scores(e)) + 1 / (RRF_K + ranks_from_scores(b))
    for name, row in (("embeddings", e), ("bm25", b), ("hybride", rrf)):
        pages = top_pages(np.argsort(-row))
        for k in KS:
            if gold & set(pages[:k]):
                hits[name][k] += 1
        if not gold & set(pages):
            misses[name].append(q["id"])

n = len(evaluable)
print(chunks_path.name, f"({n} questions)")
for name in methods:
    scores = " | ".join(f"@{k}={hits[name][k]}/{n} ({hits[name][k]/n:.2f})" for k in KS)
    print(f"{name:11s} {scores}")
    print(f"            manquees a @5 : {', '.join(misses[name]) or '-'}")
    