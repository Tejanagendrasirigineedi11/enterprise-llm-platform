from rag.pipeline import RAG

rag = RAG()

print("\nType 'exit' to stop.\n")

while True:
    q = input("You: ")
    
    if q.lower() in ["exit", "quit"]:
        print("Goodbye 👋")
        break

    print("\nAI:\n", rag.ask(q))