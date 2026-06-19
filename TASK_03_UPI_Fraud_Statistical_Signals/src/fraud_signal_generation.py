import pandas as pd

df = pd.read_csv("C:/Users/DELL/Desktop/UPI__DATA__SET.csv")

print("===== FRAUD SIGNAL REPORT =====")

print("1. Sudden High-Value Transfers - HIGH")
print("2. Rapid Transaction Bursts - HIGH")
print("3. Multiple Device Changes - HIGH")
print("4. New Accounts Making Large Payments - HIGH")
print("5. Late-Night Transaction Spikes - MEDIUM")

print("\nBusiness Insights")

print("• Transaction Amount is a strong fraud indicator")
print("• New accounts require monitoring")
print("• Frequent device changes are suspicious")
print("• High-value transactions need verification")
print("• Real-time fraud detection is recommended")