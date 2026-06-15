import pandas as pd

df = pd.read_csv("data/DS5_element_prices_monthly.csv")

print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())