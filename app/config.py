import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

# Set DATA_DIR=/var/data when a persistent disk is mounted by the host.
DATA_DIR = Path(os.getenv("DATA_DIR", str(ROOT_DIR / "data"))).expanduser()
UPLOAD_DIR = DATA_DIR / "uploads"
VECTOR_DIR = DATA_DIR / "vector_store"
VECTOR_INDEX_PATH = str(VECTOR_DIR / "faiss_index" / "index")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

try:
    MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "15"))
except ValueError as exc:
    raise RuntimeError("MAX_UPLOAD_MB must be a positive integer.") from exc
if MAX_UPLOAD_MB <= 0:
    raise RuntimeError("MAX_UPLOAD_MB must be a positive integer.")

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
Path(VECTOR_INDEX_PATH).parent.mkdir(parents=True, exist_ok=True)
