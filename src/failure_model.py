import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("data/DS6_historical_failures_2000.csv")

# Convert categorical columns
categorical_cols = [
    "structure_type",
    "material",
    "location",
    "corrosion_environment",
    "failure_mode",
    "detected_by"
]

for col in categorical_cols:
    df[col] = df[col].astype("category").cat.codes

# Features
X = df[
    [
        "event_year",
        "structure_type",
        "material",
        "age_at_event_years",
        "corrosion_rate_mm_yr",
        "replacement_value_USD",
        "repair_cost_USD",
        "loss_ratio",
        "warning_lead_months",
        "was_predicted"
    ]
]

# Target
y = df["severity"]

# Split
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

model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("\nFailure Model Accuracy:")
print(accuracy)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save
joblib.dump(model, "models/failure_model.pkl")

print("\nFailure model saved successfully!")