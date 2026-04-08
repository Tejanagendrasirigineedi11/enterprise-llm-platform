import faiss
import numpy as np
import json
import os

INDEX_PATH = "data/index/faiss.index"
DOCS_PATH = "data/index/docs.json"

index = None
documents = []


def load_index():
    """Load a pre-built FAISS index and document list from disk if they exist."""
    global index, documents
    if os.path.exists(INDEX_PATH) and os.path.exists(DOCS_PATH):
        index = faiss.read_index(INDEX_PATH)
        with open(DOCS_PATH, "r", encoding="utf-8") as f:
            raw = json.load(f)
        # docs.json may be a list of dicts {"path":..., "text":...} or plain strings
        documents = [d["text"] if isinstance(d, dict) else d for d in raw]
        print(f"Loaded FAISS index with {index.ntotal} vectors and {len(documents)} docs.")


def add_vectors(vectors, texts):
    """Add new vectors and their corresponding text chunks to the in-memory index."""
    global index, documents
    vectors = np.array(vectors).astype("float32")
    if index is None:
        dim = vectors.shape[1]
        index = faiss.IndexFlatL2(dim)
    index.add(vectors)
    documents.extend(texts)


def add_embeddings(embeddings, texts):
    """Alias kept for backward compatibility."""
    add_vectors(embeddings, texts)


def search(query_vec, k=3):
    """Return the top-k document chunks closest to query_vec."""
    global index, documents

    if index is None or len(documents) == 0:
        return []

    query_vec = np.array(query_vec).astype("float32").reshape(1, -1)
    D, I = index.search(query_vec, k)

    results = []
    for i in I[0]:
        if 0 <= i < len(documents):
            results.append(documents[i])

    return results


# Load existing index when the module is first imported
load_index()
