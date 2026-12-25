import asyncio
from contextlib import asynccontextmanager
from datetime import datetime, timezone

from fastapi import FastAPI

from app.checker import check_site, load_sites

from pathlib import Path
from fastapi.responses import FileResponse

CHECK_INTERVAL = 60

INDEX_FILE = Path(__file__).resolve().parent / "index.html"

latest = {"checked_at": None, "results": []}


def run_checks():
    latest["results"] = [check_site(url) for url in load_sites()]
    latest["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")

async def check_loop():
    while True:
        await asyncio.to_thread(run_checks)
        await asyncio.sleep(CHECK_INTERVAL)


@asynccontextmanager
async def lifespan(app):
    task = asyncio.create_task(check_loop())
    yield
    task.cancel()

app = FastAPI(title="pulsewatch", version="0.2.0", lifespan=lifespan)

@app.get("/")
def index():
    return FileResponse(INDEX_FILE)

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/status")
def status():
    return latest
