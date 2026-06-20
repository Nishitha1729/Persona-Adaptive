import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

VECTOR_DB_DIR = "./chroma_db"

COLLECTION_NAME = "support_kb"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

TOP_K = 3

CONFIDENCE_THRESHOLD = 0.45

EMBED_MODEL = "text-embedding-004"

GENERATION_MODEL = "gemini-2.5-flash"