import pandas as pd


def clean_data(df):

    df = df.copy()

    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates()

    df["name"] = df["name"].astype("string").str.strip().str.title()

    df["email"] = df["email"].astype("string").str.strip().str.lower()

    df["city"] = df["city"].astype("string").str.strip().str.title()

    df["status"] = df["status"].astype("string").str.strip().str.lower()

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df["customer_id"] = pd.to_numeric(
        df["customer_id"], errors="coerce"
    )

    return df