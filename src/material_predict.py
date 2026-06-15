import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/material_model.pkl")

print("Enter Material Properties")

band_gap = float(input("Band Gap (eV): "))
bulk_modulus = float(input("Bulk Modulus (GPa): "))
shear_modulus = float(input("Shear Modulus (GPa): "))
density = float(input("Density (g/cm3): "))
melting_point = float(input("Melting Point (K): "))

data = pd.DataFrame({
    "band_gap_eV": [band_gap],
    "bulk_modulus_GPa": [bulk_modulus],
    "shear_modulus_GPa": [shear_modulus],
    "density_g_cm3": [density],
    "melting_point_K": [melting_point]
})

prediction = model.predict(data)

if prediction[0] == 1:
    print("\nMaterial is STABLE")
else:
    print("\nMaterial is UNSTABLE")