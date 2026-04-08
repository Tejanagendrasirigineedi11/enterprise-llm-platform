<<<<<<< HEAD
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from rag.pipeline import RAG
from rag.document_loader import load_pdf, load_txt
=======
from fastapi import FastAPI
from pydantic import BaseModel
from rag.pipeline import RAG
from fastapi import UploadFile, File
from rag.document_loader import load_pdf
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
from rag.text_splitter import split_text
from rag.embeddings import embed_text
from rag.vector_store import add_vectors
import os
<<<<<<< HEAD

=======
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
os.makedirs("documents", exist_ok=True)

app = FastAPI(title="Enterprise LLM Platform")

rag = RAG()

<<<<<<< HEAD

class Query(BaseModel):
    question: str


=======
class Query(BaseModel):
    question: str

>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
@app.get("/")
def home():
    return {"message": "Enterprise LLM API running"}

<<<<<<< HEAD

=======
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
@app.post("/ask")
def ask(q: Query):
    result = rag.ask(q.question)
    return {"answer": result}

<<<<<<< HEAD

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    filename = file.filename or "uploaded_file"
    file_location = f"documents/{filename}"

    with open(file_location, "wb") as f:
        f.write(await file.read())

    # Load text depending on file type
    if filename.lower().endswith(".pdf"):
        text = load_pdf(file_location)
    elif filename.lower().endswith(".txt"):
        text = load_txt(file_location)
    else:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Please upload a PDF or TXT file."
        )

    if not text.strip():
        raise HTTPException(status_code=422, detail="Could not extract any text from the document.")

    # Split text into overlapping chunks, embed them, and add to vector store
    chunks = split_text(text)
    vectors = embed_text(chunks)
    add_vectors(vectors, chunks)

    return {
        "message": "Document uploaded and indexed successfully",
        "filename": filename,
        "chars": len(text),
        "chunks_indexed": len(chunks),
    }
=======
@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    
    file_location = f"documents/{file.filename}"
    
    with open(file_location, "wb") as f:
        f.write(await file.read())
    
    text = load_pdf(file_location)
    
    return {"message": "Document uploaded", "chars": len(text)}
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
