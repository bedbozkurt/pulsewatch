import time
from dataclasses import dataclass
from pathlib import Path

import httpx

SITES_FILE = Path(__file__).resolve().parent.parent / "sites.txt"


@dataclass
class CheckResult:
    url: str
    status: str
    code: int
    seconds: float


def load_sites(path=SITES_FILE):
    lines = path.read_text().splitlines()
    return [line.strip() for line in lines if line.strip()]


def check_site(url):
    start = time.perf_counter()
    try:
        response = httpx.get(url, timeout=10)
        code = response.status_code
    except httpx.RequestError:
        code = 0
    seconds = time.perf_counter() - start
    status = "UP" if 200 <= code < 400 else "DOWN"
    return CheckResult(url, status, code, round(seconds, 3))


if __name__ == "__main__":
    for site in load_sites():
        result = check_site(site)
        print(result.status, result.code, f"{result.seconds}s", result.url)
