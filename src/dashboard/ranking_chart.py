import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/jccs_real_ranking.csv"
)

plt.figure(figsize=(10, 6))

plt.bar(
    df["country"],
    df["JCCS"]
)

plt.title(
    "Japanese Challenge Competitiveness Score"
)

plt.xlabel("Country")
plt.ylabel("JCCS")

plt.tight_layout()
plt.savefig(
    "data/processed/jccs_ranking_chart.png"
)

plt.show()