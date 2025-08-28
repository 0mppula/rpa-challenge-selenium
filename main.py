import pandas as pd


def main():
    df = pd.read_excel("data.xlsx")
    print(df.head())


main()
