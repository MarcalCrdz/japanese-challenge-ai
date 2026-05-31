import pandas as pd

from src.features.competitiveness_score import calculate_jccs

df = pd.read_csv("data/raw/jccs_dataset.csv")

df["JCCS"] = df.apply(
    lambda row: calculate_jccs(
        rd=row["RD"],
        education=row["Education"],
        productivity=row["Productivity"],
        hightech=row["HighTechExports"],
        industry=row["IndustryGDP"],
        growth=row["GDPGrowth"]
    ),
    axis=1
)

df = df.sort_values("JCCS", ascending=False)

print(df[["Country", "JCCS"]])