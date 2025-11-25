import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize(df):
    # Heatmapa korelacji - tylko kolumny numeryczne
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    plt.figure(figsize=(10, 8))
    sns.heatmap(numeric_df.corr(), annot=False, cmap='coolwarm')
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig("outputs/correlation_matrix.png")
    plt.close()

    # Wykres temperatury w czasie
    plt.figure(figsize=(12, 6))
    if not pd.api.types.is_datetime64_any_dtype(df["Date"]):
        df["Date"] = pd.to_datetime(df["Date"], utc=True)
    plt.plot(df["Date"], df["Temperature (C)"])
    plt.title("Temperature Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature (C)")
    plt.tight_layout()
    plt.savefig("outputs/prediction_plot.png")
    plt.close()

if __name__ == "__main__":
    from load_data import load_data
    from preprocess import preprocess

    df = preprocess(load_data())
    visualize(df)
