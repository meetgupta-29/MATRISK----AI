import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load data
df = pd.read_csv("data/DS4_crossdomain_features_daily.csv")

# Fill missing values
df = df.fillna(df.mean(numeric_only=True))

# Features
X = df[
    [
        "supply_disruption_prob",
        "substitution_elasticity",
        "green_premium_per_kg",
        "carbon_intensity_virgin",
        "carbon_intensity_recycled",
        "herfindahl_index"
    ]
]

# Target
y = df["mqi"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
mae = mean_absolute_error(y_test, predictions)

print("\nCross-Domain Model MAE:")
print(mae)

# Save
joblib.dump(model, "models/crossdomain_model.pkl")

print("\nCross-Domain model saved successfully!")