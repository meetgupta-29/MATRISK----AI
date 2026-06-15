import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load Dataset
df = pd.read_csv("data/DS3_infrastructure_bridges_5000.csv")

df.columns = df.columns.str.strip()

print(df.columns.tolist())

# Features
X = df[
    [
        "age_years",
        "corrosion_rate_mm_yr",
        "condition_rating",
        "remaining_thickness_mm",
        "fatigue_cycles_millions"
    ]
]

# Target
y = df["insurance_premium_K_yr"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, predictions)

print("\nBridge Model MAE:")
print(mae)

# Save
joblib.dump(model, "models/bridge_model.pkl")

print("\nBridge model saved successfully!")