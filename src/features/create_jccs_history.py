import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv(
    "data/raw/worldbank_history.csv"
)

features = [
    "gdp_growth",
    "exports_gdp",
    "hightech_exports",
    "industry_gdp",
    "rd_spending"
]

# remove anos incompletos
df = df.dropna(subset=features)

scaler = MinMaxScaler()

df_scaled = df.copy()

df_scaled[features] = (
    scaler.fit_transform(df[features])
    * 100
)

df_scaled["JCCS"] = (
    df_scaled["gdp_growth"] * 0.15 +
    df_scaled["exports_gdp"] * 0.20 +
    df_scaled["hightech_exports"] * 0.25 +
    df_scaled["industry_gdp"] * 0.20 +
    df_scaled["rd_spending"] * 0.20
)

df_scaled.to_csv(
    "data/processed/jccs_history.csv",
    index=False
)

print(df_scaled.head())

print("\nDataset Shape:")
print(df_scaled.shape)

print("\nSaved:")
print("data/processed/jccs_history.csv")