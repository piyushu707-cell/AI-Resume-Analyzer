import os
from dotenv import load_dotenv

load_dotenv()

# ==============================
# API Configuration
# ==============================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ==============================
# LLM Configuration
# ==============================

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "llama-3.3-70b-versatile"
)

TEMPERATURE = 0

# ==============================
# Embedding
# ==============================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "BAAI/bge-base-en-v1.5"
)

# ==============================
# Chunk Settings
# ==============================

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# ==============================
# Retrieval
# ==============================

TOP_K = 5

# ==============================
# Paths
# ==============================

RESUME_FOLDER = "resumes"

UPLOAD_FOLDER = "uploaded_resume"

CHROMA_PATH = "chroma_db"