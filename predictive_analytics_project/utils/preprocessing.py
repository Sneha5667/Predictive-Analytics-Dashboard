
import pandas as pd

def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna(method='ffill')

    for col in df.columns:
        if 'date' in col.lower():
            df[col] = pd.to_datetime(df[col], errors='coerce')

    return df
