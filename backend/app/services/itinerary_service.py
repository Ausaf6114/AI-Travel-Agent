import os
import requests
from dotenv import load_dotenv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)


OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

print("OpenRouter key loaded:", bool(OPENROUTER_API_KEY))

def generate_itinerary(
    destination: str,
    budget: int,
    days: int,
    interests: str | None = None,
    travel_style: str | None = None
):
    prompt = f"""
You are an expert AI travel planner for India.

Create a personalized travel itinerary based on the following details:

Destination: {destination}
Total Budget: ₹{budget}
Number of Days: {days}
Interests: {interests or "Not specified"}
Travel Style: {travel_style or "Not specified"}

Create a practical and realistic day-by-day itinerary.

For each day include:
- Morning activity
- Afternoon activity
- Evening activity
- Food recommendation

Also include:
- Estimated budget breakdown
- Important travel tips

Keep the response clear, structured, and useful.
"""

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openrouter/free",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful AI travel planning assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]