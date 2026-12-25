from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.db import latest_results

INDEX_FILE = Path(__file__).resolve().parent / "index.html"

app = FastAPI(title="pulsewatch", version="0.3.0")


@app.get("/")
def index():
    return FileResponse(INDEX_FILE)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/status")
def status():
    return latest_results()
