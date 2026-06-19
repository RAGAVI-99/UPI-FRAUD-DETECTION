import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

fraud = df[df['fraud'] == 1]['amount']
normal = df[df['fraud'] == 0]['amount']

t_stat, p_value = ttest_ind(
    fraud,
    normal,
    equal_var=False
)

print("T Statistic:", t_stat)
print("P Value:", p_value)

if p_value < 0.05:
    print("Reject H0")
    print("Transaction amount significantly affects fraud.")
else:
    print("Fail to Reject H0")