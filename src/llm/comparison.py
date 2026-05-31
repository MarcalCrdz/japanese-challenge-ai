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


def compare_countries(country1, country2):

    prompt = f"""
    Compare these two countries using the provided metrics.

    COUNTRY 1
    {country1}

    COUNTRY 2
    {country2}

    Provide:

    1. Which country is more competitive
    2. Main strengths of each country
    3. Main weaknesses of each country
    4. Final conclusion

    Keep the answer under 250 words.
    """

    response = model.generate_content(prompt)

    return response.text