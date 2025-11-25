from sklearn.linear_model import LinearRegression
import numpy as np

def predict(df):
    df["target"] = df["Temperature (C)"].shift(-1)

    df = df.dropna()

    X = df["Temperature (C)"].values.reshape(-1,1)
    y = df["target"].values

    model = LinearRegression()
    model.fit(X, y)

    pred = model.predict(X)

    print("Example prediction:")
    print("If today temp =", X[-1][0], " then predicted =", pred[-1])

    return model

if __name__ == "__main__":
    from load_data import load_data
    from preprocess import preprocess
    df = preprocess(load_data())
    predict(df)