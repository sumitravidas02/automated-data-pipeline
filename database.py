import sqlite3
import pandas as pd


def load_database(df):

    conn = sqlite3.connect("database/pipeline.db")

    df.to_sql(
        "customers",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Data successfully loaded into database.")