import pandas as pd
import io

def read_csv_to_dataframe(csv_str: str):
    df = pd.read_csv("/opt/airflow/data/output.csv")

    return df
