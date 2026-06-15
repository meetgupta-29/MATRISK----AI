import pandas as pd

df = pd.read_csv("data/DS4_crossdomain_features_daily.csv")

print(df.head())
print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())