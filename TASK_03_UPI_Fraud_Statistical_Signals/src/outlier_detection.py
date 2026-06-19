import pandas as pd
from scipy.stats import zscore

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

amount_col = "amount"

Q1 = df[amount_col].quantile(0.25)
Q3 = df[amount_col].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

iqr_outliers = df[
    (df[amount_col] < lower) |
    (df[amount_col] > upper)
]

print("IQR Outliers:", len(iqr_outliers))

df["z_score"] = zscore(df[amount_col])

z_outliers = df[abs(df["z_score"]) > 3]

print("Z-Score Outliers:", len(z_outliers))