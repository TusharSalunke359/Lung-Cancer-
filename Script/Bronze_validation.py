import pandas as pd
import os
from datetime import datetime

RAW_PATH = "Raw Data"
LOG_PATH = "logs/bronze_validation_log.txt"

def validate_file(file_name):

    file_path = os.path.join(RAW_PATH, file_name)

    print(f"\nValidating file: {file_name}")

    try:
        df = pd.read_csv(file_path)

        total_records = len(df)
        total_columns = len(df.columns)

        null_count = df.isnull().sum().sum()
        duplicate_count = df.duplicated().sum()

        print("Total Records:", total_records)
        print("Total Columns:", total_columns)
        print("Null Values:", null_count)
        print("Duplicate Records:", duplicate_count)

        # Critical column validation example
        if "patient_id" in df.columns:
            null_ids = df["patient_id"].isnull().sum()
            print("Null patient_id:", null_ids)

        # Save validation log
        with open(LOG_PATH, "a") as log:
            log.write(f"{datetime.now()} - {file_name} | Records: {total_records}, Nulls: {null_count}, Duplicates: {duplicate_count}\n")

        print("Validation Successful")

    except Exception as e:
        print("Error reading file:", e)

        with open(LOG_PATH, "a") as log:
            log.write(f"{datetime.now()} - {file_name} | ERROR: {str(e)}\n")


def run_validation():

    if not os.path.exists("logs"):
        os.makedirs("logs")

    files = os.listdir(RAW_PATH)

    for file in files:
        if file.endswith(".csv"):
            validate_file(file)


if __name__ == "__main__":
    run_validation()
