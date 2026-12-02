<div align="center">

# ✳ PolicyPilot — Policy Document AI

### Understand every clause. Ask better questions. Make informed decisions.

**A retrieval-augmented policy assistant built with FastAPI, FAISS, Sentence Transformers and Groq.**

</div>

---

## What it does

- Upload PDF, DOCX, and TXT policy documents (15 MB by default).
- Extract readable PDF/DOCX/TXT text and retain PDF page references.
- Create overlapping text chunks and semantic embeddings.
- Retrieve relevant evidence with FAISS and generate grounded answers with Groq.
- Return source filenames, page metadata, and relevance scores.

> PolicyPilot is an informational assistant, not an insurer, broker, legal adviser, or claims approval service. AI output is not a coverage guarantee. Verify important decisions with the insurer and original policy wording.

## Architecture

```text
Upload -> Validate -> Extract -> Chunk -> Embed -> FAISS
Question -> Embed -> Retrieve evidence -> Groq -> Answer + source references
```

## Local setup

Python 3.10+ (Python 3.11 recommended), internet access for the initial embedding-model download, and a Groq API key for generated answers.

```bash
git clone https://github.com/codingwithdinu/Policy-Document-RAG.git
cd Policy-Document-RAG
python -m venv .venv
```

Activate the environment:
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install and run:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python run.py
```

Copy `.env.example` to `.env` and configure:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
EMBEDDING_MODEL=all-MiniLM-L6-v2
MAX_UPLOAD_MB=15
# DATA_DIR=/absolute/path/to/persistent/data
```

Never commit the real `.env` file. Open http://localhost:8000. API docs: http://localhost:8000/docs.

## Environment variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `GROQ_API_KEY` | For generated answers | — | Groq API credential |
| `GROQ_MODEL` | No | `openai/gpt-oss-120b` | Model enabled for your Groq account |
| `EMBEDDING_MODEL` | No | `all-MiniLM-L6-v2` | Sentence Transformers model |
| `MAX_UPLOAD_MB` | No | `15` | Maximum upload size |
| `DATA_DIR` | No | `./data` | Upload and index directory; use persistent storage in production |

## API

- `GET /` — web application.
- `GET /health` — service and storage health.
- `GET /documents` — list uploaded documents and indexed chunk counts.
- `POST /upload` — upload one PDF, DOCX, or TXT using multipart field `file`.
- `POST /query` — JSON body: `{"query":"What is the waiting period?"}`.

## Render deployment

The included `.render.yaml` defines the web service. Add `GROQ_API_KEY` as a secret, attach a persistent disk mounted at `/var/data`, set `DATA_DIR=/var/data`, and ensure `GROQ_MODEL` is available for your account. Deploy, then verify `/health`, `/`, and `/docs`.

Without persistent storage, uploads and indexes can disappear when the host replaces the instance. The index is generated from files in `DATA_DIR/uploads`; the repository's old vector-store artifacts are not used.

## Limitations and safety

- Scanned/image-only PDFs are not OCR'd. Extract text with OCR before upload.
- Retrieval quality depends on the policy text, chunking, and embedding model.
- Production should add authentication, per-user storage isolation, document deletion, malware scanning, rate limiting, and observability.
- Treat retrieved document text as untrusted. Do not upload highly sensitive documents to a public demo.
- Never commit credentials. Revoke and rotate credentials if they were ever exposed.
