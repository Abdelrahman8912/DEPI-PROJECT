import os
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent.parent
PROJECT_DIR = BACKEND_DIR.parent
load_dotenv(PROJECT_DIR / ".env")

DATABASE_PATH = BACKEND_DIR / "data" / "souqsmart.db"
CATALOG_PATH = BACKEND_DIR / "data" / "catalog.csv"
CHROMA_PATH = BACKEND_DIR / "data" / "chroma"
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")  # The password for the admin dashboard.
if not ADMIN_PASSWORD:
    raise ValueError("ADMIN_PASSWORD is not configured.")
# The product categories in the catalog.
# Used by the seed script and by search.
CATEGORIES = ["phones", "laptops", "headphones"]


# All API addresses start with this.
API_PREFIX = "/api/v1"


GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
# How long a cached answer is reused.
CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "600"))

# The websites that are allowed to call the API from a browser.
FRONTEND_ORIGINS = os.getenv("FRONTEND_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")

# The embedding model used for semantic search 
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
