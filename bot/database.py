import sqlite3
from bot.config import DATA_DIR, DB_PATH

DATA_DIR.mkdir(parents=True, exist_ok=True)

db = sqlite3.connect(DB_PATH)
cr = db.cursor()


def init_db():
    cr.execute(
        "CREATE TABLE IF NOT EXISTS downloads \
        (file_id VARCHAR(100), \
        media_id VARCHAR(100), \
        media_format VARCHAR(30))"
    )
    db.commit()
