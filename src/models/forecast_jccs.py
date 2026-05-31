import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv(
    "data/processed/jccs_history.csv"
)

results = []

for country in df["country"].unique():

    country_df = df[
        df["country"] == country
    ]

    X = country_df[["year"]]
    y = country_df["JCCS"]

    model = LinearRegression()

    model.fit(X, y)

    prediction = model.predict(
        [[2030]]
    )[0]

    results.append({
        "country": country,
        "forecast_2030": prediction
    })

forecast_df = pd.DataFrame(
    results
)

forecast_df = forecast_df.sort_values(
    "forecast_2030",
    ascending=False
)

print("\n=== JCCS Forecast 2030 ===\n")

print(forecast_df)

forecast_df.to_csv(
    "data/processed/jccs_forecast_2030.csv",
    index=False
)