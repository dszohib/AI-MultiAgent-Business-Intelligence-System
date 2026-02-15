import pandas as pd

def load_and_preprocess_data(path="data/company_data.csv"):
    df = pd.read_csv(path)

    df["date"] = pd.to_datetime(df["date"])

    df["profit"] = df["revenue"] - df["expenses"]

    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year

    df["department"] = df["department"].astype("category").cat.codes
    df["region"] = df["region"].astype("category").cat.codes

    return df
