"""
Sonora Tilton
IS303 - A06

Weather Analysis - Analyzes weather trends in a number of cities in Utah
to find average monthly snow trends and average and highest temperature by city

Inputs:
- weather_data.csv: 36 rows of info, columns: city, month, average high temp, 
average low temp, precipitation, snowfall, and average humidity

Processes:
- load_data(): reads csv into dataframe
- clean_data(): drops rows with missing values, fix any non-numeric values in avg_high_f, and standardizes cities to title case
- validate_data(): asserts no missing values, all temperatures are numeric and converts them to integers
- analyze_data(): groupby city for total snowfall, groupby city for average highest temperature,
groupby city for highest temperature overall
- create_chart(): bar chart of snowfall by city

Outputs:
- Total snowfall for each city (printed table)
- Average temp for each city (printed table)
- Highest temp for each city (printed table)
- Bar chart saved as total_snowfall.png

"""

import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename="weather_data.csv"):
    """Load CSV and return a DataFrame."""
    df = pd.read_csv("weather_data.csv")
    print(f"Loaded {len(df)} rows from {filename}")
    return df

def clean_data(df):
    df = df.dropna(subset=["precipitation_in"])
    df = df.dropna(subset=["snowfall_in"])
    df = df.dropna(subset=["avg_humidity_pct"])

    df["city"] = df["city"].str.title()

    print(f"After cleaning: {len(df)} rows")
    df["avg_high_f"] = df["avg_high_f"].str.replace("F", "")

    return df

def validate_data(df):
    assert df["precipitation_in"].notna().all(), "Precipication still has missing values."
    assert df["snowfall_in"].notna().all(), "Snowfall still has missing values."
    assert df["avg_humidity_pct"].notna().all(), "Humidity still has missing values."
    assert pd.to_numeric(df["avg_high_f"], errors="coerce").notna().all(), "Non-numeric values found in average high temperature."
    df["avg_high_f"] = df["avg_high_f"].astype(int)
    assert len(df) > 0, "DataFrame is empty after cleaning"
    print("All validation checks passed")
    return df
    

def analyze_data(df):
    total_snowfall = df.groupby("city")["snowfall_in"].sum()
    print(total_snowfall)
    print(df.groupby("city")["avg_high_f"].mean().round(1))
    print(df.groupby("city")["avg_high_f"].max())
    return total_snowfall


def create_chart(total_snowfall):
    total_snowfall.plot(kind="bar", color="lightblue")
    plt.title("Total Snowfall per City in Utah")
    plt.xlabel("City")
    plt.ylabel("Total Snowfall (in.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("total_snowfall.png")
    plt.show()
    print("\nChart saved as total_snowfall.png")

#Main Flow
df = load_data()
df = clean_data(df)
df = validate_data(df)
total_snowfall = analyze_data(df)
df = create_chart(total_snowfall)