import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load Dataset
df = pd.read_csv("data/DS2_commodity_prices_10yr.csv")

# Remove missing values
df = df.dropna()

# Create target (next day's close price)
df["future_close"] = df["close"].shift(-1)

# Remove last row
df = df.dropna()

features = [
    "open",
    "high",
    "low",
    "volume",
    "daily_return",
    "return_5d",
    "return_21d",
    "volatility_21d_ann",
    "rsi_14",
    "macd",
    "momentum_10d"
]

X = df[features]
y = df["future_close"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

print("\nMean Absolute Error:")
print(mae)

joblib.dump(model, "models/commodity_model.pkl")

print("\nCommodity model saved successfully!")