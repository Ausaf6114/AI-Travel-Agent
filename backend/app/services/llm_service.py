import os
import requests
from pathlib import Path
from dotenv import load_dotenv


# -----------------------------
# Environment setup
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)


OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)


# -----------------------------
# Model configuration
# -----------------------------
# OpenRouter allows a maximum
# of 3 models in the fallback array

LLM_MODELS = [
    "inclusionai/ling-3.0-flash-fin:free",
    "nvidia/nemotron-3-nano-30b-a3b:free",
    "google/gemma-3-27b-it:free"
]


# -----------------------------
# LLM generation function
# -----------------------------

def generate_llm_response(
    prompt: str,
    system_prompt: str
):

    # Check API key
    if not OPENROUTER_API_KEY:
        raise ValueError(
            "OPENROUTER_API_KEY is not configured."
        )

    # Request headers
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    # Request payload
    data = {
        "models": LLM_MODELS,

        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:

        # Send request to OpenRouter
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=data,
            timeout=60
        )

        # -----------------------------
        # Basic debugging
        # -----------------------------

        print("\n===== OPENROUTER DEBUG =====")
        print("Status Code:", response.status_code)

        # Only print response when error occurs
        if response.status_code != 200:
            print(
                "Error Response:",
                response.text
            )

        print("============================\n")

        # Raise error if request failed
        response.raise_for_status()

        # Convert response to JSON
        result = response.json()

        # -----------------------------
        # Success debugging
        # -----------------------------

        print(
            "\n===== OPENROUTER RESPONSE DEBUG ====="
        )

        print(
            "Model used:",
            result.get("model", "Unknown")
        )

        print(
            "=====================================\n"
        )

        # Extract generated response
        content = (
            result
            .get("choices", [{}])[0]
            .get("message", {})
            .get("content")
        )

        # Validate response
        if not content:
            raise ValueError(
                "LLM returned an empty response."
            )

        return content

    except requests.exceptions.Timeout:

        raise RuntimeError(
            "The AI model took too long to respond. "
            "Please try again."
        )

    except requests.exceptions.RequestException as error:

        raise RuntimeError(
            f"OpenRouter request failed: {str(error)}"
        )