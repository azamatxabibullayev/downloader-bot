import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DOWNLOADS_DIR = BASE_DIR / "downloads"
COOKIES_PATH = DATA_DIR / "cookies.txt"
DB_PATH = DATA_DIR / "video-downloader.db"

load_dotenv(BASE_DIR / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_SERVER_URL = os.getenv("API_SERVER_URL")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set. Check your .env file.")

if not API_SERVER_URL:
    raise ValueError("API_SERVER_URL is not set. Check your .env file.")
