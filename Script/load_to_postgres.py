import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
from datetime import datetime

# -----------------------------------
# PostgreSQL Connection
# -----------------------------------

user = "postgres"
password = "123456"
host = "localhost"
port = "5432"
database = "lung_cancer_dw"

engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")

# -----------------------------------
# TRUNCATE FACT TABLES
# -----------------------------------

with engine.connect() as conn:
    conn.execute(text("TRUNCATE TABLE fact_diagnosis CASCADE"))
    conn.execute(text("TRUNCATE TABLE fact_followup CASCADE"))
    conn.execute(text("TRUNCATE TABLE fact_lifestyle_risk CASCADE"))
    conn.execute(text("TRUNCATE TABLE fact_medical_tests CASCADE"))
    conn.execute(text("TRUNCATE TABLE fact_symptoms CASCADE"))
    conn.commit()

print("Fact tables truncated successfully")


# -----------------------------------
# LOAD DIM PATIENT (SCD TYPE 2)
# -----------------------------------

df_patient = pd.read_csv("cleaned_data/patient_demographic_cleaned.csv")

df_patient = df_patient.rename(columns={
    "Patient_ID": "patient_id",
    "Name": "name",
    "Age": "age",
    "Gender": "gender",
    "City": "city",
    "Occupation": "occupation",
    "Family_History_of_Cancer": "family_history_of_cancer",
    "Genetic_History": "genetic_history",
    "Date": "record_date"
})

# Replace Unknown values
df_patient = df_patient.replace("Unknown", None)

# Convert numeric columns safely
df_patient["age"] = pd.to_numeric(df_patient["age"], errors="coerce").astype("Int64")

df_patient["family_history_of_cancer"] = pd.to_numeric(
    df_patient["family_history_of_cancer"], errors="coerce"
).astype("Int64")

# Replace NaN with None
df_patient = df_patient.replace({np.nan: None})

now = datetime.now()

with engine.connect() as conn:

    for _, row in df_patient.iterrows():

        row_dict = row.to_dict()

        result = conn.execute(text("""
        SELECT * FROM dim_patient
        WHERE patient_id = :pid AND is_current = 1
        """), {"pid": row_dict["patient_id"]}).fetchone()

        # Insert if patient not exists
        if result is None:

            conn.execute(text("""
            INSERT INTO dim_patient
            (patient_id,name,age,gender,city,occupation,
            family_history_of_cancer,genetic_history,record_date,
            processed_date,source_file,start_date,end_date,is_current)

            VALUES
            (:patient_id,:name,:age,:gender,:city,:occupation,
            :family_history_of_cancer,:genetic_history,:record_date,
            :processed_date,:source_file,:start_date,NULL,1)
            """), {**row_dict, "start_date": now})

        else:

            # Check if attributes changed
            if (
                result.city != row_dict["city"]
                or result.occupation != row_dict["occupation"]
            ):

                # Close old record
                conn.execute(text("""
                UPDATE dim_patient
                SET end_date = :end_date,
                    is_current = 0
                WHERE patient_id = :pid AND is_current = 1
                """), {
                    "pid": row_dict["patient_id"],
                    "end_date": now
                })

                # Insert new version
                conn.execute(text("""
                INSERT INTO dim_patient
                (patient_id,name,age,gender,city,occupation,
                family_history_of_cancer,genetic_history,record_date,
                processed_date,source_file,start_date,end_date,is_current)

                VALUES
                (:patient_id,:name,:age,:gender,:city,:occupation,
                :family_history_of_cancer,:genetic_history,:record_date,
                :processed_date,:source_file,:start_date,NULL,1)
                """), {**row_dict, "start_date": now})

    conn.commit()

print("dim_patient SCD Type 2 applied")


# -----------------------------------
# LOAD FACT SYMPTOMS
# -----------------------------------

df_symptoms = pd.read_csv("cleaned_data/symptom_based_cleaned.csv")

df_symptoms = df_symptoms.replace("Unknown", None)
df_symptoms = df_symptoms.replace({np.nan: None})
df_symptoms.columns = df_symptoms.columns.str.lower()

df_symptoms.to_sql("fact_symptoms", engine, if_exists="append", index=False)

print("fact_symptoms loaded")


# -----------------------------------
# LOAD FACT MEDICAL TESTS
# -----------------------------------

df_tests = pd.read_csv("cleaned_data/medical_test_results_cleaned.csv")

df_tests = df_tests.replace("Unknown", None)
df_tests = df_tests.replace({np.nan: None})
df_tests.columns = df_tests.columns.str.lower()

df_tests.to_sql("fact_medical_tests", engine, if_exists="append", index=False)

print("fact_medical_tests loaded")


# -----------------------------------
# LOAD FACT LIFESTYLE
# -----------------------------------

df_lifestyle = pd.read_csv("cleaned_data/lifestyle_risk_factors_cleaned.csv")

df_lifestyle = df_lifestyle.replace("Unknown", None)
df_lifestyle = df_lifestyle.replace({np.nan: None})
df_lifestyle.columns = df_lifestyle.columns.str.lower()

df_lifestyle.to_sql("fact_lifestyle_risk", engine, if_exists="append", index=False)

print("fact_lifestyle_risk loaded")


# -----------------------------------
# LOAD FACT FOLLOWUP
# -----------------------------------

df_followup = pd.read_csv("cleaned_data/followup_outcome_cleaned.csv")

df_followup = df_followup.replace("Unknown", None)
df_followup = df_followup.replace({np.nan: None})
df_followup.columns = df_followup.columns.str.lower()

df_followup.to_sql("fact_followup", engine, if_exists="append", index=False)

print("fact_followup loaded")


# -----------------------------------
# LOAD FACT DIAGNOSIS
# -----------------------------------

df_diagnosis = pd.read_csv("cleaned_data/diagnosis_information_cleaned.csv")

df_diagnosis = df_diagnosis.replace("Unknown", None)
df_diagnosis = df_diagnosis.replace({np.nan: None})

df_diagnosis = df_diagnosis.rename(columns={
    "Patient_ID": "patient_id",
    "Cancer_Stage": "cancer_stage"
})

# Add missing columns
df_diagnosis["tumor_size"] = None
df_diagnosis["metastasis"] = None

df_diagnosis = df_diagnosis[
    [
        "patient_id",
        "cancer_stage",
        "tumor_size",
        "metastasis",
        "processed_date",
        "source_file"
    ]
]

df_diagnosis.to_sql("fact_diagnosis", engine, if_exists="append", index=False)

print("fact_diagnosis loaded")


print("All data loaded successfully into PostgreSQL")