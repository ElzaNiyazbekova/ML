import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "ml.db"


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS input_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bill_length_mm REAL,
                bill_depth_mm REAL,
                flipper_length_mm REAL,
                body_mass_g REAL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY,
                prediction TEXT,
                prediction_timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id) REFERENCES input_data (id)
            )
        """)


if __name__ == "__main__":
    init_db()
    print("Tables 'input_data' and 'predictions' are ready.")