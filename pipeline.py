import pandas as pd
from data_cleaning import clean_data
from data_validation import validate_data
from database import load_database


def run_pipeline():

    print("Starting data pipeline...")

    df = pd.read_csv("data/raw_data.csv")

    print("Raw data collected.")

    df = clean_data(df)

    print("Data cleaning completed.")

    cleaned, rejected, report = validate_data(df)

    print("Data validation completed.")

    cleaned.to_csv(
        "data/cleaned_data.csv",
        index=False
    )

    rejected.to_csv(
        "reports/rejected_records.csv",
        index=False
    )

    load_database(cleaned)

    report_df = pd.DataFrame(
        list(report.items()),
        columns=["Metric", "Value"]
    )

    with pd.ExcelWriter(
        "reports/data_quality_report.xlsx",
        engine="openpyxl"
    ) as writer:

        report_df.to_excel(
            writer,
            sheet_name="Quality Report",
            index=False
        )

        cleaned.to_excel(
            writer,
            sheet_name="Valid Data",
            index=False
        )

        rejected.to_excel(
            writer,
            sheet_name="Rejected Data",
            index=False
        )

    print("Quality report generated.")

    return report