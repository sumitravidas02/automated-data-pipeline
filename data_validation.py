import pandas as pd


def validate_data(df):

    df = df.copy()

    required_columns = [
        "customer_id",
        "name",
        "email",
        "city",
        "order_date",
        "amount",
        "status"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    missing_values = df[required_columns].isnull().sum().sum()

    duplicate_records = df.duplicated().sum()

    invalid_emails = ~df["email"].str.match(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        na=False
    )

    invalid_amounts = df["amount"].isna() | (df["amount"] < 0)

    invalid_dates = df["order_date"].isna()

    invalid_status = ~df["status"].isin(
        ["completed", "pending", "cancelled"]
    )

    invalid_customer_id = (
        df["customer_id"].isna() |
        (df["customer_id"] <= 0) |
        (df["customer_id"] % 1 != 0)
    )

    invalid_names = df["name"].isna() | (df["name"].str.len() == 0)

    invalid_cities = df["city"].isna() | (df["city"].str.len() == 0)

    invalid_records = (
        invalid_emails |
        invalid_amounts |
        invalid_dates |
        invalid_status |
        invalid_customer_id |
        invalid_names |
        invalid_cities
    )

    rejected = df[invalid_records].copy()

    cleaned = df[~invalid_records].copy()

    report = {
        "Total Records": len(df),
        "Missing Values": int(missing_values),
        "Duplicate Records": int(duplicate_records),
        "Invalid Emails": int(invalid_emails.sum()),
        "Invalid Amounts": int(invalid_amounts.sum()),
        "Invalid Dates": int(invalid_dates.sum()),
        "Invalid Status": int(invalid_status.sum()),
        "Invalid Customer IDs": int(invalid_customer_id.sum()),
        "Invalid Names": int(invalid_names.sum()),
        "Invalid Cities": int(invalid_cities.sum()),
        "Rejected Records": len(rejected),
        "Valid Records": len(cleaned)
    }

    return cleaned, rejected, report