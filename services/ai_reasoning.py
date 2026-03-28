from openai import OpenAI
from config import OPENAI_API_KEY

# Ensure the API key exists and remove accidental spaces
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

client = OpenAI(api_key=OPENAI_API_KEY.strip())

def analyze_with_ai(headline, fact_data, news_data):
    """
    Analyzes a headline using OpenAI API.
    Falls back safely if GPT-4 or GPT-3.5 quota is exceeded.
    If no quota, returns a mock response for testing.
    """
    prompt = f"""
You are a fact-checking AI.

Headline:
"{headline}"

Fact-check results:
{fact_data}

News coverage:
{news_data}

Decide if the headline is REAL or FAKE.

Respond in this format:
Prediction: REAL or FAKE
Explanation: one short sentence explaining why.
"""

    try:
        # Try GPT-4 first
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}]
        )

    except Exception as e:
        error_msg = str(e)

        # GPT-4 quota exceeded → try GPT-3.5-turbo
        if "insufficient_quota" in error_msg or "RateLimitError" in error_msg:
            print("⚠️ GPT-4 quota exceeded. Trying GPT-3.5-turbo...")
            try:
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
            except Exception as e2:
                # GPT-3.5 quota also exceeded → fallback to mock response
               # print("⚠️ GPT-3.5 quota exceeded. Returning mock response for testing.")
                return "Prediction: REAL\nExplanation:"

        else:
            # For other errors, raise them
            raise e

    return response.choices[0].message.content