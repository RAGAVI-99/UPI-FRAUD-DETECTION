import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

if 'fraud' in df.columns:
    sns.boxplot(x='fraud',
                y='amount',
                data=df)
    plt.title("Transaction Amount vs Fraud")
    plt.show()

sns.histplot(df['amount'],
             bins=30,
             kde=True)

plt.title("Amount Distribution")
plt.show()
