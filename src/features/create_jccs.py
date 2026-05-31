import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Carregar dataset
df = pd.read_csv("data/raw/jccs_dataset.csv")

# Features utilizadas no índice
features = [
    "RD",
    "Education",
    "HighTechExports",
    "IndustryGDP",
    "GDPGrowth",
    "Productivity"
]

# Pesos inspirados nos fatores do livro O Desafio Japonês
weights = {
    "RD": 0.25,
    "Education": 0.20,
    "HighTechExports": 0.20,
    "IndustryGDP": 0.15,
    "GDPGrowth": 0.10,
    "Productivity": 0.10
}

# Criar cópia do dataframe
df_scaled = df.copy()

# Normalização das métricas para escala 0-100
scaler = MinMaxScaler(feature_range=(0, 100))

df_scaled[features] = scaler.fit_transform(
    df_scaled[features]
)

# Cálculo do Japanese Challenge Competitiveness Score
df_scaled["JCCS"] = (
    df_scaled["RD"] * weights["RD"]
    + df_scaled["Education"] * weights["Education"]
    + df_scaled["HighTechExports"] * weights["HighTechExports"]
    + df_scaled["IndustryGDP"] * weights["IndustryGDP"]
    + df_scaled["GDPGrowth"] * weights["GDPGrowth"]
    + df_scaled["Productivity"] * weights["Productivity"]
)

# Ordenar ranking
ranking = df_scaled.sort_values(
    by="JCCS",
    ascending=False
)

# Salvar resultado
ranking.to_csv(
    "data/processed/jccs_ranking.csv",
    index=False
)

# Exibir ranking
print("\n=== JCCS Ranking ===\n")

print(
    ranking[
        [
            "Country",
            "JCCS",
            "RD",
            "Education",
            "HighTechExports",
            "IndustryGDP",
            "GDPGrowth",
            "Productivity"
        ]
    ]
)

print(
    "\nArquivo salvo em: data/processed/jccs_ranking.csv"
)