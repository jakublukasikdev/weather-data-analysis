# Weather Data Analysis

This project analyzes historical weather data, visualizes trends, and provides a simple predictive model for temperature using Python.

## Project Overview

The goal of this project is to:

1. Load and preprocess weather data.
2. Explore the dataset with basic statistics and correlations.
3. Visualize trends and relationships between features.
4. Build a simple linear regression model to predict the next day's temperature based on today's temperature.

## Project Structure

weather-data-analysis/
├── data/ # folder for CSV data (not included in repo)
│ └── .gitkeep # placeholder file to keep the folder in Git
├── outputs/ # folder for generated plots
├── src/ # source code
│ ├── load_data.py
│ ├── preprocess.py
│ ├── analyze.py
│ ├── visualize.py
│ └── predict.py
├── README.md
└── requirements.txt


---

## Dataset

The dataset (`weather.csv`) should be placed in the `data/` folder. It contains the following columns:

- `Formatted Date`
- `Summary`
- `Precip Type`
- `Temperature (C)`
- `Apparent Temperature (C)`
- `Humidity`
- `Wind Speed (km/h)`
- `Wind Bearing (degrees)`
- `Visibility (km)`
- `Loud Cover`
- `Pressure (millibars)`
- `Daily Summary`

**Important:** The CSV file is **not included** in the repository.  
You can download the dataset from your source or use your local copy and place it in the `data/` folder.

---

## Installation

1. Create a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
2. Install dependencies:
pip install -r requirements.txt

##Usage

Run scripts from the src folder in the following order:
python src/load_data.py
python src/preprocess.py
python src/analyze.py
python src/visualize.py
python src/predict.py


Outputs

outputs/correlation_matrix.png – heatmap of correlations between numeric features

outputs/prediction_plot.png – temperature over time plot

Console outputs from analyze.py and predict.py scripts

Key Features

Data cleaning and preprocessing with Pandas

Visualization with Matplotlib and Seaborn

Simple Linear Regression for next-day temperature prediction

Modular scripts for easy execution

Tips & Recommendations

Ensure weather.csv is placed in the data/ folder before running the scripts.

All scripts are modular and can be run individually.

Generated plots are automatically saved in the outputs/ folder.

You can replace the linear regression model with more advanced ML models if desired.
License

This project is open-source under the MIT License.
