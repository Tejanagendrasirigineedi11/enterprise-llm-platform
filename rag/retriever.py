from rag.embeddings import embed_text
from rag.vector_store import search


class Retriever:

    def retrieve(self, question, k=3):

        # convert question → embedding
        q_vec = embed_text([question])[0]

        # search FAISS
        docs = search(q_vec, k)

        return docs