import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/DS1_material_properties_5500.csv")

plt.figure(figsize=(8,5))
df["band_gap_eV"].hist(bins=30)

plt.title("Band Gap Distribution")
plt.xlabel("Band Gap")
plt.ylabel("Frequency")

plt.show()