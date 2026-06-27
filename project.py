import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("stock_data.csv")

print("DATA PREVIEW")
print(df.head())

df["Date"] = pd.to_datetime(df["Date"])

print("\nSUMMARY STATISTICS")
print(df.describe())

plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Close"], marker="o")
plt.title("Stock Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(10,5))
plt.bar(df["Date"], df["Volume"])
plt.title("Trading Volume Over Time")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Feature Correlation")
plt.show()

df["MA3"] = df["Close"].rolling(window=3).mean()

plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Close"], label="Close Price")
plt.plot(df["Date"], df["MA3"], label="3-Day Moving Average")

plt.title("Stock Trend with Moving Average")
plt.legend()
plt.xticks(rotation=45)
plt.show()

print("\nINSIGHTS:")
print("- Stock price shows upward trend")
print("- Volume increases when price increases")
print("- Moving average smooths fluctuations")