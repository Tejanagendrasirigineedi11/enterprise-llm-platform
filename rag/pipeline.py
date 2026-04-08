<<<<<<< HEAD
import os
import json
from transformers import pipeline
from rag.retriever import Retriever

FINETUNED_MODEL_PATH = "finetuned-model"
DEFAULT_MODEL = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"


def is_valid_model(path):
    """Check folder contains a complete loadable model with config.json."""
    config_path = os.path.join(path, "config.json")
    if not os.path.isfile(config_path):
        return False
    try:
        with open(config_path, "r") as f:
            config = json.load(f)
        return "model_type" in config
    except Exception:
        return False


=======
from transformers import pipeline
from rag.retriever import Retriever

>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
class RAG:

    def __init__(self):

<<<<<<< HEAD
        if is_valid_model(FINETUNED_MODEL_PATH):
            model_id = FINETUNED_MODEL_PATH
            print(f"Loading fine-tuned model from '{FINETUNED_MODEL_PATH}'...")
        else:
            model_id = DEFAULT_MODEL
            print(f"Loading default model '{DEFAULT_MODEL}'...")

        self.llm = pipeline(
            "text-generation",
            model=model_id
=======
        print("Loading LLM...")

        self.llm = pipeline(
            "text-generation",
            model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
        )

        self.retriever = Retriever()


    def ask(self, question):

<<<<<<< HEAD
        docs = self.retriever.retrieve(question)
        context = "\n".join(docs) if docs else "No relevant documents found."

        prompt = (
            f"<|system|>\n"
            f"You are a helpful AI assistant. Use the context below to answer the question clearly and concisely.\n"
            f"Context: {context}</s>\n"
            f"<|user|>\n"
            f"{question}</s>\n"
            f"<|assistant|>\n"
        )

        result = self.llm(
            prompt,
            max_new_tokens=200,
            temperature=0.7,
            do_sample=True,
            repetition_penalty=1.1,
        )

        full_text = result[0]["generated_text"]

        if "<|assistant|>" in full_text:
            answer = full_text.split("<|assistant|>")[-1].strip()
        else:
            answer = full_text[len(prompt):].strip()

        return answer
=======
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
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
