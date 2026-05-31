import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def generate_insight(country_data):

    prompt = f"""
    Analyze this country's competitiveness profile.

    Country: {country_data['country']}

    JCCS: {country_data['JCCS']}

    GDP Growth: {country_data['gdp_growth']}
    Industry GDP: {country_data['industry_gdp']}
    Exports GDP: {country_data['exports_gdp']}
    High Tech Exports: {country_data['hightech_exports']}
    R&D Spending: {country_data['rd_spending']}

    Provide:

    1. Strengths
    2. Weaknesses
    3. Recommendations

    Keep the answer under 200 words.
    """

    response = model.generate_content(
        prompt
    )

    return response.text