import json
import sys
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = "intfloat/multilingual-e5-small"

# Usage : python src/inspect_question.py data/processed/chunks_800.json q13
chunks = json.load(open(sys.argv[1], encoding="utf-8"))
qs = {q["id"]: q for q in json.load(open("evaluation/questions.json", encoding="utf-8"))}
q = qs[sys.argv[2]]

model = SentenceTransformer(MODEL)
P = model.encode(["passage: " + c["text"] for c in chunks], normalize_embeddings=True, show_progress_bar=False)
v = model.encode(["query: " + q["question"]], normalize_embeddings=True, show_progress_bar=False)[0]
scores = P @ v

print("QUESTION :", q["question"])
print("ATTENDU  :", q["document"], "p.", q["page"])
for rank, j in enumerate(np.argsort(-scores)[:5], start=1):
    c = chunks[j]
    print(f"\n#{rank} {c['document']} p.{c['page']} score={scores[j]:.3f}")
    print(c["text"][:300])

gold = {(q["document"], q["page"])}
for src in q.get("autres_sources", []):
    gold.add((src["document"], src["page"]))
for rank, j in enumerate(np.argsort(-scores), start=1):
    if (chunks[j]["document"], chunks[j]["page"]) in gold:
        print(f"\nBON PASSAGE : rang {rank}, score={scores[j]:.3f}")
        print(chunks[j]["text"][:300])
        break