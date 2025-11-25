import pandas as pd

def load_data():
    df = pd.read_csv("data/weather.csv")
    print("Loaded dataset with shape:", df.shape)
    return df

if __name__ == "__main__":
    load_data()
import os
print(os.listdir("data"))