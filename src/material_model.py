import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report

# Load Dataset
df = pd.read_csv("data/DS1_material_properties_5500.csv")

# Features
X = df[
    [
        "band_gap_eV",
        "bulk_modulus_GPa",
        "shear_modulus_GPa",
        "density_g_cm3",
        "melting_point_K"
    ]
]

# Target
y = df["is_stable"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:")
print(accuracy)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save Model
joblib.dump(model, "models/material_model.pkl")

print("\nModel saved successfully!")