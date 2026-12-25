import os

import psycopg
from psycopg.rows import dict_row

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS checks (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    checked_at timestamptz NOT NULL DEFAULT now(),
    url text NOT NULL,
    status text NOT NULL,
    code integer NOT NULL,
    seconds double precision NOT NULL
)
"""

INSERT_CHECK = "INSERT INTO checks (url, status, code, seconds) VALUES (%s, %s, %s, %s)"

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)

def init_db():
    with connect() as conn:
        conn.execute(CREATE_TABLE)


def save_results(results):
    with connect() as conn:
        for r in results:
            conn.execute(INSERT_CHECK, (r.url, r.status, r.code, r.seconds))

if __name__ == "__main__":
    from app.checker import check_site, load_sites

    init_db()
    save_results([check_site(url) for url in load_sites()])
    print("Saved")
