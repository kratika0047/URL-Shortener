from fastapi import FastAPI
from fastapi.responses import RedirectResponse
import sqlite3
from shorten_technique import Validate_URL, Shorten_Technique
from database.database_models import URLRequest
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "./database/URLs.db"

def init_db():
    db = sqlite3.connect(DB_PATH)
    cursor = db.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS URLs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        long_url TEXT NOT NULL,
        short_url TEXT UNIQUE NOT NULL,
        technique TEXT NOT NULL
    )
    """)
    db.commit()
    db.close()

init_db()

def generate_url_shorten(long_url: str, technique: str) -> str:
    if Validate_URL().validate_long_URL(long_url):
        if technique == "base62":
            return Shorten_Technique.base62(long_url)
        elif technique == "hash":
            return Shorten_Technique.hash(long_url)
        elif technique == "random":
            return Shorten_Technique.random(long_url)
        else:
            return "invalid-technique"
    else:
        return "invalid-url"

@app.post("/shorten")
def shorten_url(request: URLRequest):
    short_url = generate_url_shorten(request.long_url, request.technique)

    db = sqlite3.connect(DB_PATH)
    cursor = db.cursor()
    cursor.execute("INSERT OR IGNORE INTO URLs (long_url, short_url, technique) VALUES (?, ?, ?)",
                   (request.long_url, short_url, request.technique))
    db.commit()
    db.close()

    return {"short_url": short_url}

@app.get("/original/{short_url}")
def get_original(short_url: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT long_url FROM URLs WHERE short_url=?", (short_url,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {"original_url": row[0]}
    else:
        return {"original_url": None}

@app.get("/{short_url}")
def redirect_to_original(short_url: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT long_url FROM URLs WHERE short_url=?", (short_url,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return RedirectResponse(url=row[0])
    else:
        return {"error": "Short URL not found"}
