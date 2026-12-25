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

SELECT_LATEST = """
SELECT url, status, code, seconds, checked_at
FROM checks
WHERE checked_at = (SELECT max(checked_at) FROM checks)
ORDER BY id
"""

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)

def init_db():
    with connect() as conn:
        conn.execute(CREATE_TABLE)


def save_results(results):
    with connect() as conn:
        for r in results:
            conn.execute(INSERT_CHECK, (r.url, r.status, r.code, r.seconds))

def latest_results():
    with connect() as conn:
        rows = conn.execute(SELECT_LATEST).fetchall()
    checked_at = rows[0]["checked_at"] if rows else None
    return {"checked_at": checked_at, "results": rows}
