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

def analyze_forecast(forecast_df):

    prompt = f"""
    Analyze this JCCS forecast ranking.

    {forecast_df.to_string()}

    Explain:

    - Why the top countries rank highly
    - Why Brazil is behind
    - Main economic trends

    Keep under 200 words.
    """

    response = model.generate_content(prompt)

    return response.text