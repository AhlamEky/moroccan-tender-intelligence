import json
import sys
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL = "intfloat/multilingual-e5-small"
K = 5

# Usage : python src/retrieval_eval.py data/processed/chunks_page.json
chunks_path = sys.argv[1]

with open(chunks_path, encoding="utf-8") as f:
    chunks = json.load(f)
with open("evaluation/questions.json", encoding="utf-8") as f:
    questions = json.load(f)

# Questions evaluables : une reponse existe, et ce n'est pas le manuscrit
evaluable = [q for q in questions
             if q["type"] not in ("sans_reponse", "manuscrit") and q["page"]]

model = SentenceTransformer(MODEL)

# Le modele e5 demande ces prefixes
passages = ["passage: " + c["text"] for c in chunks]
queries = ["query: " + q["question"] for q in evaluable]

P = model.encode(passages, normalize_embeddings=True, show_progress_bar=False)
Q = model.encode(queries, normalize_embeddings=True, show_progress_bar=False)

scores = Q @ P.T  # similarite cosinus
hits, misses = 0, []

for i, q in enumerate(evaluable):
    gold = {(q["document"], q["page"])}
    for src in q.get("autres_sources", []):
        gold.add((src["document"], src["page"]))
    top = np.argsort(-scores[i])[:K]
    found = [(chunks[j]["document"], chunks[j]["page"]) for j in top]
    if gold & set(found):
        hits += 1
    else:
        misses.append((q["id"], q["question"], sorted(gold), found))

n = len(evaluable)
print(f"{chunks_path}")
print(f"Recall@{K} (page) : {hits}/{n} = {hits / n:.2f}")
print("\nQuestions manquees :")
for qid, text, gold, found in misses:
    print(f"- {qid} {text[:70]}")
    print(f"    attendu : {gold}")
    print(f"    trouve  : {found}")