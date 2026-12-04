import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

import pandas as pd
import joblib

from db import DB_PATH, init_db

MODEL_PATH = Path(__file__).resolve().with_name("log_reg.joblib")
FEATURES = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]


def run_batch_prediction() -> int:
    init_db()

    with closing(sqlite3.connect(DB_PATH)) as conn:
        df = pd.read_sql_query(
            """
            SELECT source.*
            FROM input_data AS source
            LEFT JOIN predictions AS result ON result.id = source.id
            WHERE result.id IS NULL
            """,
            conn,
        )

        if df.empty:
            print("No new data to predict")
            return 0

        model = joblib.load(MODEL_PATH)
        predictions = model.predict(df[FEATURES])
        timestamp = datetime.now().isoformat(timespec="seconds")
        conn.executemany(
            """
            INSERT INTO predictions (id, prediction, prediction_timestamp)
            VALUES (?, ?, ?)
            """,
            [
                (int(row_id), str(prediction), timestamp)
                for row_id, prediction in zip(df["id"], predictions)
            ],
        )
        conn.commit()

    print(f"Predictions saved for {len(predictions)} rows")
    return len(predictions)


if __name__ == "__main__":
    run_batch_prediction()