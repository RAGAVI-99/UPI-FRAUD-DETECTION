import sys

try:
    import pandas as pd
except ImportError as e:
    raise ImportError(
        "pandas is required to run this script. Install it with `pip install pandas`."
    ) from e

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Data Cleaned Successfully")