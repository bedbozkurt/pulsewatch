import time

from app.checker import check_site, load_sites
from app.db import init_db, save_results

CHECK_INTERVAL = 60


def main():
    init_db()
    while True:
        results = [check_site(url) for url in load_sites()]
        save_results(results)
        print(f"Saved {len(results)} results", flush=True)
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
