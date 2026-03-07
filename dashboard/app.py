import streamlit as st
import requests

st.title("Enterprise LLM Dashboard")

question = st.text_input("Ask something:")

if st.button("Ask AI"):
    response = requests.post(
        "http://localhost:8000/ask",
        json={"question": question}
    )

    if response.status_code == 200:
        st.success(response.json()["answer"])
    else:
        st.error("API not running")

uploaded_file = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    response = requests.post(
        "http://localhost:8000/upload",
        files=files
    )

    st.sidebar.success("Document Indexed")