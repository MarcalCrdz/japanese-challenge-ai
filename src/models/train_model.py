import pandas as pd
import pickle

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

df = pd.read_csv(
    "data/processed/jccs_history.csv"
)

features = [
    "gdp_growth",
    "exports_gdp",
    "hightech_exports",
    "industry_gdp",
    "rd_spending"
]

X = df[features]
y = df["JCCS"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

predictions = model.predict(
    X_test
)

print("\n=== Metrics ===")

print(
    "R2:",
    round(r2_score(y_test, predictions), 4)
)

print(
    "MAE:",
    round(mean_absolute_error(y_test, predictions), 4)
)
import os

os.makedirs("models", exist_ok=True)

with open(
    "models/jccs_model.pkl",
    "wb"
) as f:
    pickle.dump(model, f)

print("\nModel saved.")