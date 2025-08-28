import pandas as pd


def load_data(file_path: str):
    df = pd.read_excel(file_path)
    return df.to_dict(orient="records")
