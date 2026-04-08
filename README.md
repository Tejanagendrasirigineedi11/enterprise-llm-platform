# Enterprise LLM Platform

A production-ready Retrieval-Augmented Generation (RAG) platform built with FastAPI, FAISS, Sentence Transformers, TinyLlama, and Streamlit.

---

## Architecture

```
                ┌─────────────────────────────────────┐
                │         Streamlit Dashboard          │
                │   (dashboard/app.py  :8501)          │
                └──────────────┬──────────────────────┘
                               │ HTTP
                ┌──────────────▼──────────────────────┐
                │          FastAPI Backend             │
                │   (api/main.py  :8000)               │
                │  POST /ask   POST /upload            │
                └────────────┬──────────────────────--┘
              ┌──────────────┴──────────────────┐
              │          RAG Pipeline            │
              │  Embeddings → FAISS → TinyLlama  │
              └──────────────────────────────────┘
```

**Key components:**

- `rag/document_loader.py` — loads PDF and TXT files
- `rag/text_splitter.py` — splits text into overlapping 500-char chunks
- `rag/embeddings.py` — encodes text with `all-MiniLM-L6-v2`
- `rag/vector_store.py` — FAISS index; loads pre-built index on startup
- `rag/retriever.py` — embeds a query and retrieves top-k chunks from FAISS
- `rag/pipeline.py` — builds a context-augmented prompt and runs TinyLlama
- `api/main.py` — FastAPI server exposing `/ask` and `/upload`
- `dashboard/app.py` — Streamlit UI for querying and uploading documents
- `evaluation/` — batch metrics runner and Streamlit evaluation dashboard
- `training/finetune.py` — LoRA fine-tuning script using PEFT

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Build the FAISS index from the sample docs

```bash
python -m rag.indexer
```

This reads all `.txt` files in `data/docs/`, embeds them with Sentence Transformers, and saves the index to `data/index/`.

### 3. Start the API server

```bash
uvicorn api.main:app --reload --port 8000
```

The API loads the pre-built FAISS index automatically on startup.

### 4. Start the Streamlit dashboard (in a second terminal)

```bash
streamlit run dashboard/app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## API Endpoints

| Method | Endpoint  | Description |
|--------|-----------|-------------|
| GET    | `/`       | Health check |
| POST   | `/ask`    | Ask a question — `{"question": "..."}` |
| POST   | `/upload` | Upload a PDF or TXT document for indexing |

**Example — ask a question:**

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is RAG?"}'
```

**Example — upload a document:**

```bash
curl -X POST http://localhost:8000/upload \
  -F "file=@my_document.pdf"
```

---

## Docker

```bash
# Build and run everything (API + dashboard)
docker-compose up --build
```

- API available at `http://localhost:8000`
- Dashboard available at `http://localhost:8501`

---

## AWS ECS Deployment

This project is production-deployed on **AWS ECS Fargate** using a rolling deployment strategy.

### Prerequisites
- AWS CLI configured (`aws configure`)
- Docker installed
- ECR repository created

### 1. Authenticate Docker to ECR
```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
```

### 2. Build and push the image
```bash
docker build -t enterprise-llm .
docker tag enterprise-llm:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/enterprise-llm:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/enterprise-llm:latest
```

### 3. Deploy to ECS
```bash
aws ecs update-service \
  --cluster enterprise-llm-cluster \
  --service enterprise-llm-service \
  --force-new-deployment \
  --region us-east-1
```

### 4. Monitor deployment
```bash
aws ecs describe-services \
  --cluster enterprise-llm-cluster \
  --services enterprise-llm-service \
  --region us-east-1 \
  --query "services[0].deployments"
```

### 5. Check logs
```bash
aws logs tail /ecs/enterprise-llm --region us-east-1
```

### AWS Resources Used
| Resource | Name |
|----------|------|
| ECS Cluster | enterprise-llm-cluster |
| ECS Service | enterprise-llm-service |
| ECR Repository | enterprise-llm |
| CloudWatch Log Group | /ecs/enterprise-llm |

> **Note:** `python-multipart` is required in `requirements.txt` for FastAPI file upload (`UploadFile`) to work. Without it the container will crash on startup.

---

## Kubernetes

```bash
kubectl apply -f k8s/api.yaml
kubectl apply -f k8s/dashboard.yaml
```

---

## Fine-tuning (Optional)

Fine-tune TinyLlama on a custom dataset using LoRA/PEFT:

```bash
python training/finetune.py
```

The fine-tuned model is saved to `finetuned-model/`.

---

## Evaluation

Run the batch evaluation script to measure latency and response quality:

```bash
python evaluation/metrics.py
```

Or launch the interactive evaluation dashboard:

```bash
streamlit run evaluation/dashboard.py
```

---

## Project Structure

```
enterprise-llm-platform/
├── api/
│   └── main.py              # FastAPI server
├── rag/
│   ├── document_loader.py   # PDF and TXT loaders
│   ├── text_splitter.py     # Overlapping chunker
│   ├── embeddings.py        # Sentence Transformer encoder
│   ├── vector_store.py      # FAISS index wrapper
│   ├── retriever.py         # Query-time retrieval
│   ├── indexer.py           # Offline index builder
│   └── pipeline.py          # Full RAG chain (retrieve + generate)
├── dashboard/
│   └── app.py               # Streamlit chat UI
├── evaluation/
│   ├── metrics.py           # CLI batch evaluator
│   └── dashboard.py         # Streamlit eval dashboard
├── training/
│   └── finetune.py          # LoRA fine-tuning with PEFT
├── data/
│   ├── docs/                # Sample knowledge-base documents
│   └── index/               # Pre-built FAISS index (auto-generated)
├── k8s/                     # Kubernetes manifests
├── .github/workflows/       # CI/CD pipeline
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```
