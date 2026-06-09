import pandas as pd
import os

RAW_PATH = "Raw Data"

files = os.listdir(RAW_PATH)

for file in files:
    if file.endswith(".csv"):
        df = pd.read_csv(f"{RAW_PATH}/{file}")
        print("Loaded into DataFrame:", file)
        print(df)                     
        print("Total Records:", df.shape[0])
        print("----------------------------------")

