import random
import sqlite3
from contextlib import closing

from db import DB_PATH, init_db


def add_data() -> None:
    init_db()
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        for _ in range(5):
            conn.execute(
                "INSERT INTO input_data "
                "(bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g) "
                "VALUES (?, ?, ?, ?)",
                (
                    round(random.uniform(35, 58), 1),
                    round(random.uniform(13, 21), 1),
                    float(random.randint(175, 230)),
                    float(random.randint(2800, 6000)),
                ),
            )

    print("Inserted 5 new rows")


if __name__ == "__main__":
    add_data()
