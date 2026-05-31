import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Carregar dados reais
df = pd.read_csv("data/raw/worldbank_data.csv")

features = [
    "rd_spending",
    "hightech_exports",
    "industry_gdp",
    "exports_gdp",
    "gdp_growth"
]

weights = {
    "rd_spending": 0.30,
    "hightech_exports": 0.25,
    "industry_gdp": 0.20,
    "exports_gdp": 0.15,
    "gdp_growth": 0.10
}

# Remover linhas com valores ausentes
df = df.dropna()

# Normalização
scaler = MinMaxScaler(feature_range=(0, 100))

df_scaled = df.copy()

df_scaled[features] = scaler.fit_transform(
    df_scaled[features]
)

# Score
df_scaled["JCCS"] = (
    df_scaled["rd_spending"] * weights["rd_spending"]
    + df_scaled["hightech_exports"] * weights["hightech_exports"]
    + df_scaled["industry_gdp"] * weights["industry_gdp"]
    + df_scaled["exports_gdp"] * weights["exports_gdp"]
    + df_scaled["gdp_growth"] * weights["gdp_growth"]
)

ranking = df_scaled.sort_values(
    by="JCCS",
    ascending=False
)

ranking.to_csv(
    "data/processed/jccs_real_ranking.csv",
    index=False
)

print("\n=== JCCS REAL RANKING ===\n")
print(ranking[["country", "JCCS"]])