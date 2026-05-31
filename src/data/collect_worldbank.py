import pandas as pd
from wbdata import get_dataframe

COUNTRIES = {
    "JPN": "Japan",
    "KOR": "South Korea",
    "USA": "United States",
    "DEU": "Germany",
    "CHN": "China",
    "BRA": "Brazil",
    "IND": "India",
    "SGP": "Singapore",
    "FRA": "France",
    "GBR": "United Kingdom"
}

INDICATORS = {
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "industry_gdp": "NV.IND.TOTL.ZS",
    "exports_gdp": "NE.EXP.GNFS.ZS",
    "hightech_exports": "TX.VAL.TECH.MF.ZS",
    "rd_spending": "GB.XPD.RSDV.GD.ZS"
}


def collect_data():
    df = get_dataframe(
        INDICATORS,
        country=list(COUNTRIES.keys())
    )

    df = (
        df.reset_index()
        .sort_values("date", ascending=False)
        .groupby("country")
        .first()
        .reset_index()
    )

    numeric_columns = [
        col
        for col in df.columns
        if col not in ["country", "date"]
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df = df.dropna()

    return df


if __name__ == "__main__":

    df = collect_data()

    print("\nCOLUNAS:")
    print(df.columns.tolist())

    print("\nPRIMEIRAS LINHAS:")
    print(df.head())

    df.to_csv(
        "data/raw/worldbank_data.csv",
        index=False
    )

    print(
        "\nArquivo salvo em: data/raw/worldbank_data.csv"
    )