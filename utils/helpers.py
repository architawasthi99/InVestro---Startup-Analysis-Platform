
import numpy as np
import pandas as pd


def prepare_funding_data(df):

    overall_df = df.copy()

    overall_df['Date'] = pd.to_datetime(
        overall_df['Date'],
        dayfirst=True,
        errors='coerce'
    )

    overall_df['Year'] = overall_df['Date'].dt.year

    overall_df['InvestmentAmount_USD'] = pd.to_numeric(
        overall_df['InvestmentAmount_USD'],
        errors='coerce'
    ).fillna(0)

    return overall_df
