import os
from fastapi import FastAPI

app = FastAPI(title="Music Rec API")

@app.get("/")
def root():
    return {"status": "ok", "has_db_url": bool(os.getenv("DATABASE_URL"))}

@app.get("/health")
def health():
    return {"status": "healthy"}
