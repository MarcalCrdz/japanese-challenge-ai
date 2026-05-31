def calculate_jccs(
        rd,
        education,
        productivity,
        hightech,
        industry,
        growth
):
    score = (
        rd * 0.25 
        + education * 0.20
        + productivity * 0.20
        + hightech * 0.15
        + industry * 0.10
        + growth * 0.10
    )

    return round(score, 2)

if __name__ == "__main__":
    japan_score = calculate_jccs(
        rd = 85,
        education = 90,
        productivity = 95,
        hightech = 88,
        industry = 82,
        growth = 70
    )

    print(f"Japan JCCS: {japan_score}")