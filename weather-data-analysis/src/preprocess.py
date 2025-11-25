import pandas as pd

def preprocess(df):
    df = df.dropna()
    df["Date"] = pd.to_datetime(df["Formatted Date"], utc=True)
    df = df.sort_values(by="Date")
    return df

if __name__ == "__main__":
    from load_data import load_data
    df = load_data()
    df = preprocess(df)
    print("Preprocessed shape:", df.shape)
