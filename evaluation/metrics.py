from rag.pipeline import RAG
import time

rag = RAG()

questions = [
    "What is RAG?",
    "Explain IBM Cloud",
    "What is MLOps?"
]

for q in questions:
    start = time.time()
    ans = rag.ask(q)
    latency = round(time.time() - start, 2)

    print("\nQ:", q)
    print("Latency:", latency)
    print("Answer:", ans[:150])