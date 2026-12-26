import os
import logging
import pandas as pd

from pipeline import run_pipeline


os.makedirs("data", exist_ok=True)
os.makedirs("database", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

if __name__ == "__main__":

    try:

        if not os.path.exists("data/raw_data.csv"):

            sample_data = {
                "customer_id": [1, 2, 3, 4, 5, 6, 7, 8],
                "name": [
                    "sumit", "rahul", "amit", "priya",
                    "neha", "raj", "karan", "sumit"
                ],
                "email": [
                    "SUMIT@gmail.com",
                    "rahul@gmail.com",
                    "invalid-email",
                    "priya@gmail.com",
                    "neha@gmail.com",
                    "raj@gmail.com",
                    "karan@gmail.com",
                    "SUMIT@gmail.com"
                ],
                "city": [
                    "vadodara", "ahmedabad", "surat",
                    "mumbai", "delhi", "pune", "rajkot",
                    "vadodara"
                ],
                "order_date": [
                    "2026-01-01", "2026-01-02",
                    "2026-01-03", "invalid-date",
                    "2026-01-05", "2026-01-06",
                    "2026-01-07", "2026-01-01"
                ],
                "amount": [
                    5000, 3000, 2000, 4000,
                    -500, 6000, 7000, 5000
                ],
                "status": [
                    "completed", "pending", "completed",
                    "completed", "pending", "invalid",
                    "cancelled", "completed"
                ]
            }

            pd.DataFrame(sample_data).to_csv(
                "data/raw_data.csv",
                index=False
            )

        logging.info("Pipeline started")

        report = run_pipeline()

        logging.info("Pipeline completed successfully")

        print("\nPipeline completed successfully!")

        for key, value in report.items():
            print(f"{key}: {value}")

    except Exception as e:

        logging.exception("Pipeline failed")

        print("Pipeline Error:", e)