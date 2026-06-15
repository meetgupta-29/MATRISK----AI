import pandas as pd

df = pd.read_csv("data/DS3_infrastructure_bridges_5000.csv")

for col in df.columns:
    print(repr(col))