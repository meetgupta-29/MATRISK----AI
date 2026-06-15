import pandas as pd

# Load dataset
df = pd.read_csv("data/DS1_material_properties_5500.csv")

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())