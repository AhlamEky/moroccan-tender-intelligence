import json
import sys
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = "intfloat/multilingual-e5-small"
KS = (1, 3, 5)

# Usage : python src/retrieval_eval.py data/processed/chunks_page.json
chunks_path = Path(sys.argv[1])

with open(chunks_path, encoding="utf-8") as f:
    chunks = json.load(f)
with open("evaluation/questions.json", encoding="utf-8") as f:
    questions = json.load(f)

evaluable = [q for q in questions
             if q["type"] not in ("sans_reponse", "manuscrit") and q["page"]]

model = SentenceTransformer(MODEL)
P = model.encode(["passage: " + c["text"] for c in chunks],
                 normalize_embeddings=True, show_progress_bar=False)
Q = model.encode(["query: " + q["question"] for q in evaluable],
                 normalize_embeddings=True, show_progress_bar=False)
scores = Q @ P.T

def ranked_pages(row):
    seen, pages = set(), []
    for j in np.argsort(-row):
        key = (chunks[j]["document"], chunks[j]["page"])
        if key not in seen:
            seen.add(key)
            pages.append(key)
        if len(pages) == max(KS):
            break
    return pages

hits = {k: 0 for k in KS}
misses = []
for i, q in enumerate(evaluable):
    gold = {(q["document"], q["page"])}
    for src in q.get("autres_sources", []):
        gold.add((src["document"], src["page"]))
    pages = ranked_pages(scores[i])
    for k in KS:
        if gold & set(pages[:k]):
            hits[k] += 1
    if not gold & set(pages):
        misses.append({"id": q["id"], "question": q["question"],
                       "attendu": sorted(gold), "trouve": pages})

n = len(evaluable)
result = {"model": MODEL, "chunks": chunks_path.name, "n_questions": n,
          "recall": {f"@{k}": round(hits[k] / n, 3) for k in KS},
          "misses": misses}

print(chunks_path.name, "|", MODEL)
for k in KS:
    print(f"Recall@{k} (pages distinctes) : {hits[k]}/{n} = {hits[k] / n:.2f}")
for m in misses:
    print(f"- {m['id']} {m['question'][:70]}")
    print(f"    attendu : {m['attendu']}")
    print(f"    trouve  : {m['trouve']}")

Path("evaluation/results").mkdir(parents=True, exist_ok=True)
out = Path("evaluation/results") / f"retrieval_{chunks_path.stem}.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print("Ecrit dans", out)