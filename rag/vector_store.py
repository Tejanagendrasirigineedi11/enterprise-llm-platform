import faiss
import numpy as np

index = None
documents = []

def add_vectors(vectors, texts):
    global documents
    
    index.add(np.array(vectors))
    documents.extend(texts)

def search(query_vec, k=3):

    global index, documents

    if index is None or len(documents) == 0:
        return []

    D, I = index.search(query_vec.reshape(1, -1), k)

    results = []

    for i in I[0]:

        if i < len(documents):
            results.append(documents[i])

    return results

def add_embeddings(embeddings, texts):

    global index, documents

    dim = len(embeddings[0])

    if index is None:
        index = faiss.IndexFlatL2(dim)

    index.add(np.array(embeddings))

    documents.extend(texts)