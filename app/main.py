from fastapi import FastAPI

from app.checker import check_site, load_sites

app = FastAPI(title="pulsewatch")



@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/status")
def status():
    return [check_site(url) for url in load_sites()]
