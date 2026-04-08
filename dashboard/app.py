<<<<<<< HEAD
import os
import streamlit as st
import requests

# Reads API_URL from environment (set by Kubernetes/Docker), falls back to localhost for local dev
API_BASE = os.environ.get("API_URL", "http://localhost:8000").rstrip("/ask").rstrip("/")

=======
import streamlit as st
import requests

>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
st.title("Enterprise LLM Dashboard")

question = st.text_input("Ask something:")

if st.button("Ask AI"):
    response = requests.post(
<<<<<<< HEAD
        f"{API_BASE}/ask",
=======
        "http://localhost:8000/ask",
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
        json={"question": question}
    )

    if response.status_code == 200:
        st.success(response.json()["answer"])
    else:
        st.error("API not running")

<<<<<<< HEAD
uploaded_file = st.sidebar.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
=======
uploaded_file = st.sidebar.file_uploader("Upload PDF", type=["pdf"])
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892

if uploaded_file is not None:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
<<<<<<< HEAD
            "application/octet-stream"
=======
            "application/pdf"
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
        )
    }

    response = requests.post(
<<<<<<< HEAD
        f"{API_BASE}/upload",
        files=files
    )

    if response.status_code == 200:
        data = response.json()
        st.sidebar.success(f"Indexed {data.get('chunks_indexed', '?')} chunks from {data.get('filename', 'file')}")
    else:
        st.sidebar.error(f"Upload failed: {response.text}")
=======
        "http://localhost:8000/upload",
        files=files
    )

    st.sidebar.success("Document Indexed")
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
