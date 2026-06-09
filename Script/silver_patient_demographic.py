import pandas as pd
import os
from datetime import datetime

# Folder paths
RAW_PATH = "Raw Data"
SILVER_PATH = "cleaned_data"
LOG_PATH = "logs/silver_log.txt"

def clean_patient_demographic():

    file_name = "patient_demographic_uncleaned.csv"

    print(f"Processing Silver Layer for: {file_name}")

    file_path = os.path.join(RAW_PATH, file_name)

    try:
        # Read Bronze data
        df = pd.read_csv(file_path)

        print("Original Records:", len(df))

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Strip spaces safely (future-proof)
        string_columns = df.select_dtypes(include=["object", "string"]).columns

        for col in string_columns:
            df[col] = df[col].astype(str).str.strip()

        # Handle null values
        df = df.fillna("Unknown")

        # Standardize gender column (if exists)
        if "Gender" in df.columns:
            df["Gender"] = df["Gender"].replace({
                "M": "Male",
                "F": "Female",
                "male": "Male",
                "female": "Female",
                "UNKNOWN": "Unknown"
            })

        # Convert Yes/No to 1/0 safely
        for col in string_columns:
            df[col] = df[col].replace({
                "Yes": 1,
                "No": 0,
                "YES": 1,
                "NO": 0
            })

        # Add audit columns
        df["processed_date"] = datetime.now()
        df["source_file"] = file_name

        print("Cleaned Records:", len(df))

        # Create cleaned_data folder if not exists
        if not os.path.exists(SILVER_PATH):
            os.makedirs(SILVER_PATH)

        # Create logs folder if not exists
        if not os.path.exists("logs"):
            os.makedirs("logs")

        # Save Silver file
        output_file = "patient_demographic_cleaned.csv"
        output_path = os.path.join(SILVER_PATH, output_file)

        df.to_csv(output_path, index=False)

        print("Silver file saved at:", output_path)

        # Write success log
        with open(LOG_PATH, "a") as log:
            log.write(f"{datetime.now()} - {file_name} | Silver Clean SUCCESS | Records: {len(df)}\n")

    except Exception as e:

        print("Error:", str(e))

        # Write error log
        with open(LOG_PATH, "a") as log:
            log.write(f"{datetime.now()} - {file_name} | Silver Clean FAILED | Error: {str(e)}\n")


# Run function
if __name__ == "__main__":
    clean_patient_demographic()
