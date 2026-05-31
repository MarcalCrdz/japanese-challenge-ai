import plotly.graph_objects as go


def create_radar_chart(df, country1, country2):

    metrics = [
        "rd_spending",
        "hightech_exports",
        "industry_gdp",
        "exports_gdp",
        "gdp_growth"
    ]

    data1 = df[df["country"] == country1].iloc[0]
    data2 = df[df["country"] == country2].iloc[0]

    values1 = [data1[m] for m in metrics]
    values2 = [data2[m] for m in metrics]

    values1 += values1[:1]
    values2 += values2[:1]

    categories = [
        "R&D",
        "High Tech",
        "Industry",
        "Exports",
        "Growth"
    ]

    categories += categories[:1]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values1,
            theta=categories,
            fill="toself",
            name=country1
        )
    )

    fig.add_trace(
        go.Scatterpolar(
            r=values2,
            theta=categories,
            fill="toself",
            name=country2
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True
            )
        ),
        showlegend=True,
        height=600
    )

    return fig