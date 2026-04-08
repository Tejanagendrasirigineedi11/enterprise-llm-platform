import streamlit as st
from rag.pipeline import RAG
import time

st.title("LLM Evaluation Dashboard")

rag = RAG()

questions = [
    "What is RAG?",
    "Explain IBM Cloud",
    "What is MLOps?"
]

results = []

for q in questions:
    start = time.time()
    ans = rag.ask(q)
    latency = round(time.time() - start, 2)
    results.append((q, latency, ans[:120]))

for q, l, a in results:
    st.subheader(q)
    st.write("Latency:", l, "sec")
    st.write(a)
    st.divider()