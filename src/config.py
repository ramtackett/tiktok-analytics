from pathlib import Path
from dotenv import load_dotenv
import os

# Load .env from project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

TIKTOK_API_KEY = os.getenv("TIKTOK_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
