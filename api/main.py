from fastapi import FastAPI
from pydantic import BaseModel
from rag.pipeline import RAG
from fastapi import UploadFile, File
from rag.document_loader import load_pdf
from rag.text_splitter import split_text
from rag.embeddings import embed_text
from rag.vector_store import add_vectors
import os
os.makedirs("documents", exist_ok=True)

app = FastAPI(title="Enterprise LLM Platform")

rag = RAG()

class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Enterprise LLM API running"}

@app.post("/ask")
def ask(q: Query):
    result = rag.ask(q.question)
    return {"answer": result}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    
    file_location = f"documents/{file.filename}"
    
    with open(file_location, "wb") as f:
        f.write(await file.read())
    
    text = load_pdf(file_location)
    
    return {"message": "Document uploaded", "chars": len(text)}