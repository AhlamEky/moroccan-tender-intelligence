import json
from pathlib import Path

DOCS = {"avis.json": "AVIS_AO", "rc.json": "RC", "cps.json": "CPS"}
IN_DIR = Path("data/processed")

def clean(text):
    return " ".join(text.split())

def split_fixed(text, size, overlap):
    """Decoupe un texte en morceaux de `size` caracteres avec chevauchement."""
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks

def build(mode, size=800, overlap=150):
    out = []
    for filename, doc_name in DOCS.items():
        with open(IN_DIR / filename, encoding="utf-8") as f:
            pages = json.load(f)["pages"]
        for p in pages:
            text = clean(p["text"])
            if not text:
                continue
            parts = [text] if mode == "page" else split_fixed(text, size, overlap)
            for k, part in enumerate(parts, start=1):
                out.append({
                    "id": f"{doc_name}-p{p['page']}-{k}",
                    "document": doc_name,
                    "page": p["page"],
                    "text": part,
                })
    return out

if __name__ == "__main__":
    for mode, name in [("page", "chunks_page.json"), ("fixed", "chunks_800.json")]:
        chunks = build(mode)
        with open(IN_DIR / name, "w", encoding="utf-8") as f:
            json.dump(chunks, f, ensure_ascii=False, indent=2)
        print(f"{name} : {len(chunks)} passages")