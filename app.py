from src.llm.comparison import compare_countries
from src.llm.insights import generate_insight
from src.dashboard.radar_chart import create_radar_chart

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt



st.set_page_config(
    page_title="Japanese Challenge AI",
    page_icon="🇯🇵",
    layout="wide"
)



df = pd.read_csv(
    "data/processed/jccs_real_ranking.csv"
)

forecast_df = pd.read_csv(
    "data/processed/jccs_forecast_2030.csv"
)


st.title("🇯🇵 Japanese Challenge AI")

st.markdown("""
### Japanese Challenge Competitiveness Score (JCCS)

Índice inspirado no livro *O Desafio Japonês* de Hakan Hedberg.

O objetivo é avaliar a competitividade econômica dos países utilizando:

- Investimento em P&D
- Exportações de alta tecnologia
- Participação industrial
- Exportações
- Crescimento econômico
""")


col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "País Líder",
        df.iloc[0]["country"]
    )

with col2:
    st.metric(
        "Maior Score",
        round(df.iloc[0]["JCCS"], 2)
    )

with col3:
    st.metric(
        "Países Analisados",
        len(df)
    )


st.divider()

st.subheader("🏆 Ranking JCCS")

st.dataframe(
    df[["country", "JCCS"]],
    use_container_width=True
)


st.divider()

st.subheader("📊 Competitiveness Ranking")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
    df["country"],
    df["JCCS"]
)

ax.set_ylabel("JCCS")
ax.set_xlabel("Country")

plt.xticks(rotation=45)

st.pyplot(fig)


st.divider()

st.subheader("🔍 Country Analysis")

selected_country = st.selectbox(
    "Select a country",
    df["country"]
)

country_data = df[
    df["country"] == selected_country
]

st.dataframe(
    country_data,
    use_container_width=True
)

with st.expander("View Raw Data"):
    st.dataframe(df)


st.divider()

st.subheader("⚔️ Country Comparison")

country_1 = st.selectbox(
    "Country A",
    df["country"],
    index=0
)

country_2 = st.selectbox(
    "Country B",
    df["country"],
    index=1
)

comparison = df[
    df["country"].isin(
        [country_1, country_2]
    )
]

st.dataframe(
    comparison,
    use_container_width=True
)

st.divider()

st.subheader("📡 Radar Comparison")

radar_fig = create_radar_chart(
    df,
    country_1,
    country_2
)

st.plotly_chart(
    radar_fig,
    use_container_width=True
)


st.divider()

st.subheader("🤖 AI Analysis")

if st.button("Generate Insight"):

    selected_data = (
        df[df["country"] == selected_country]
        .iloc[0]
        .to_dict()
    )

    with st.spinner("Analyzing..."):

        insight = generate_insight(
            selected_data
        )

    st.markdown(insight)


st.divider()

st.subheader("⚔️ AI Country Comparison")

if st.button("Compare Countries"):

    data1 = (
        df[df["country"] == country_1]
        .iloc[0]
        .to_dict()
    )

    data2 = (
        df[df["country"] == country_2]
        .iloc[0]
        .to_dict()
    )

    with st.spinner(
        "Comparing countries..."
    ):

        analysis = compare_countries(
            data1,
            data2
        )

    st.markdown(analysis)


st.divider()

st.subheader("🔮 JCCS Forecast 2030")

st.dataframe(
    forecast_df,
    use_container_width=True
)

st.bar_chart(
    forecast_df.set_index("country")
)