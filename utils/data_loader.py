
import pandas as pd


def load_data():
    df = pd.read_csv("startup_funding.csv")
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
    return df
