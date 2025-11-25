import pandas as pd

def analyze(df):
    print("\n--- Basic Stats ---")
    print(df.describe())

    print("\n--- Correlation ---")
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    print(numeric_df.corr())


if __name__ == "__main__":
    from load_data import load_data
    from preprocess import preprocess
    df = preprocess(load_data())
    analyze(df)
