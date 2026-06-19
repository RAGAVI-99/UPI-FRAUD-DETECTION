# UPI Fraud Detection Using Statistical Signals

## 1. Problem Statement

Digital payment systems such as UPI have experienced rapid growth, increasing the risk of fraudulent transactions. Fraud detection is essential to identify suspicious activities and protect users from financial loss.

The objective of this project is to analyze UPI transaction data using statistical techniques and identify fraud signals based on transaction patterns, user behavior, and anomaly detection methods.

---

## 2. Dataset Description

The dataset contains UPI transaction records with attributes such as:

- Transaction Amount
- Transaction Time
- Transaction Frequency
- Account Age
- Device Change Information
- Fraud Status (Fraud / Non-Fraud)

### Dataset Features

| Feature | Description |
|----------|-------------|
| amount | Transaction value |
| fraud | Fraud indicator (0 = Normal, 1 = Fraud) |
| transaction_hour | Hour of transaction |
| daily_transactions | Number of daily transactions |
| account_age_days | Age of account in days |
| device_changed | Device change indicator |

---

## 3. Statistical Methods

The following statistical techniques were used:

### Data Understanding
- Missing Value Analysis
- Duplicate Removal
- Data Distribution Study

### Descriptive Statistics
- Mean
- Median
- Standard Deviation
- Quartiles
- Percentiles

### Outlier Detection
- Box Plot Analysis
- Interquartile Range (IQR)
- Z-Score Analysis

### Pattern Analysis
- Correlation Heatmap
- Histograms
- Scatter Plots
- Bar Charts

### Hypothesis Testing
- Independent Sample T-Test

---

## 4. Fraud Signal Findings

The following fraud indicators were identified:

### High Severity
1. Sudden High-Value Transfers
2. Rapid Transaction Bursts
3. Multiple Device Changes
4. New Accounts Making Large Payments

### Medium Severity
5. Late-Night Transaction Spikes

### Key Findings
- Fraudulent transactions tend to involve larger amounts.
- Frequent device switching is associated with suspicious behavior.
- New accounts show higher fraud risk.
- Transaction bursts may indicate automated fraud attempts.

---

## 5. Visual Analysis

The following visualizations were generated:

### Heatmap
Shows relationships between numerical variables.

### Histogram
Displays transaction amount distribution.

### Box Plot
Identifies outliers and unusual transaction values.

### Fraud vs Amount Analysis
Compares transaction amounts for fraudulent and normal transactions.

### Time-Based Fraud Analysis
Shows fraud occurrence across different hours.

### Device Change Analysis
Illustrates the relationship between device changes and fraud.

Generated images are stored in the `images/` folder.

---

## 6. Business Recommendations

### Recommendation 1
Monitor high-value transactions in real time.

### Recommendation 2
Implement additional verification for newly created accounts.

### Recommendation 3
Generate alerts for rapid transaction bursts.

### Recommendation 4
Track users with frequent device changes.

### Recommendation 5
Apply risk-based authentication for suspicious transactions.

### Recommendation 6
Develop a fraud risk scoring system using multiple indicators.

---

## 7. Future Scope

Future improvements may include:

- Machine Learning-based fraud prediction models.
- Real-time fraud monitoring dashboards.
- Advanced anomaly detection techniques.
- Deep learning approaches for fraud classification.
- Integration with live UPI transaction systems.
- Automated fraud alert generation.

---

## Project Structure

```text
TASK_03_UPI_Fraud_Statistical_Signals/
│
├── data/
├── src/
├── notebook/
├── images/
├── reports/
├── README.md
└── requirements.txt
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

## Conclusion

This project demonstrates how statistical analysis can be used to identify fraud signals in UPI transactions. By combining descriptive statistics, outlier detection, pattern analysis, and hypothesis testing, valuable insights can be generated to support fraud prevention and risk management.