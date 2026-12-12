
import pandas as pd


def load_data():
    df = pd.read_csv("startup_funding.csv")
    return df
