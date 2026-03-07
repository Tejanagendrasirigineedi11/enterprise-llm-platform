from transformers import pipeline
from rag.retriever import Retriever

class RAG:

    def __init__(self):

        print("Loading LLM...")

        self.llm = pipeline(
            "text-generation",
            model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
        )

        self.retriever = Retriever()


    def ask(self, question):

        # Retrieve relevant document chunks
        docs = self.retriever.retrieve(question)

        context = "\n".join(docs)

        # Build prompt
        prompt = f"""
Use the following context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

        result = self.llm(
            prompt,
            max_new_tokens=150,
            temperature=0.7,
            do_sample=True
        )

        return result[0]["generated_text"]