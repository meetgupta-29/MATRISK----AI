import pandas as pd

df = pd.read_csv("data/DS6_historical_failures_2000.csv")

print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())