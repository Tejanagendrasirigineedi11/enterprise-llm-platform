import os
import glob
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

DOCS_PATH = "data/docs/*.txt"
INDEX_DIR = "data/index"

def build_index():
    print("Loading documents...")
    files = glob.glob(DOCS_PATH)

    docs = []
    for f in files:
        with open(f, "r", encoding="utf-8") as file:
            docs.append({"path": f, "text": file.read()})

    model = SentenceTransformer("all-MiniLM-L6-v2")
    texts = [d["text"] for d in docs]
    vectors = model.encode(texts).astype("float32")

    os.makedirs(INDEX_DIR, exist_ok=True)

    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    faiss.write_index(index, f"{INDEX_DIR}/faiss.index")
    json.dump(docs, open(f"{INDEX_DIR}/docs.json", "w"))

    print("✅ Index built successfully!")

if __name__ == "__main__":
    build_index()