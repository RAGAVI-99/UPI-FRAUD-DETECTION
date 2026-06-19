import pandas as pd

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

print("===== DESCRIPTIVE STATISTICS =====")

print("\nMean:")
print(df.mean(numeric_only=True))

print("\nMedian:")
print(df.median(numeric_only=True))

print("\nStandard Deviation:")
print(df.std(numeric_only=True))

print("\nQuartiles:")
print(df.quantile([0.25, 0.50, 0.75], numeric_only=True))

print("\nPercentiles:")
print(df.quantile([0.90, 0.95, 0.99], numeric_only=True))