import requests
import pandas as pd

COUNTRIES = [
    "JPN",
    "KOR",
    "USA",
    "DEU",
    "CHN",
    "BRA",
    "IND",
    "SGP",
    "FRA",
    "GBR"
]

INDICATORS = {
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "industry_gdp": "NV.IND.TOTL.ZS",
    "exports_gdp": "NE.EXP.GNFS.ZS",
    "hightech_exports": "TX.VAL.TECH.MF.ZS",
    "rd_spending": "GB.XPD.RSDV.GD.ZS"
}

START_YEAR = 2010
END_YEAR = 2024


def get_indicator(country, indicator_code):

    url = (
        f"https://api.worldbank.org/v2/"
        f"country/{country}/indicator/{indicator_code}"
        f"?format=json&per_page=100"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return []

    data = response.json()

    if len(data) < 2:
        return []

    return data[1]


def collect_history():

    rows = []

    for country in COUNTRIES:

        print(f"Collecting {country}...")

        country_data = {}

        for feature, indicator in INDICATORS.items():

            values = get_indicator(
                country,
                indicator
            )

            for item in values:

                year = item["date"]

                if not year.isdigit():
                    continue

                year = int(year)

                if year < START_YEAR or year > END_YEAR:
                    continue

                value = item["value"]

                if value is None:
                    continue

                key = (country, year)

                if key not in country_data:
                    country_data[key] = {
                        "country": country,
                        "year": year
                    }

                country_data[key][feature] = value

        rows.extend(country_data.values())

    df = pd.DataFrame(rows)

    return df


if __name__ == "__main__":

    df = collect_history()

    print(df.head())

    df.to_csv(
        "data/raw/worldbank_history.csv",
        index=False
    )

    print(
        "\nSaved to data/raw/worldbank_history.csv"
    )