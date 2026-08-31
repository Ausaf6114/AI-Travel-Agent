# =================================
# AGENT SERVICE
# =================================

import json
import os
import requests

from datetime import date, timedelta

from dotenv import load_dotenv

from app.tools.weather_tool import get_weather
from app.tools.hotel_tool import search_hotels_with_prices
from app.rag.rag_service import get_destination_context


# =================================
# LOAD ENVIRONMENT VARIABLES
# =================================

load_dotenv()


OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)


OPENROUTER_URL = (
    "https://openrouter.ai/api/v1/chat/completions"
)


# =================================
# LLM-BASED MESSAGE ANALYSIS
# =================================

def analyze_user_message(message: str):

    """
    Analyze the user's message and extract:

    - Intent
    - Destination
    - Number of days
    - Budget
    - Interests
    - Check-in date
    - Check-out date
    - Number of adults
    """

    prompt = f"""
You are an intent classifier and information extractor
for an AI Travel Agent.

Analyze the user's message.

Return ONLY valid JSON.
Do not include markdown.
Do not include explanations.
Do not wrap JSON in triple backticks.

Available intents:

- DESTINATION_INFO
- WEATHER_QUERY
- HOTEL_SEARCH
- ITINERARY
- GENERAL_TRAVEL_CHAT


Extract information if available.

Use this exact JSON structure:

{{
    "intent": "intent name",
    "destination": null,
    "days": null,
    "budget": null,
    "interests": [],
    "checkin": null,
    "checkout": null,
    "adults": 2
}}


Rules:

- destination should be a city, state, country, or travel destination.
- days should be an integer.
- budget should be a number without currency symbols.
- interests should be a list of travel interests.
- checkin must use YYYY-MM-DD format.
- checkout must use YYYY-MM-DD format.
- adults should be an integer.
- If checkin or checkout is not mentioned, use null.
- If adults is not mentioned, use 2.
- If information is not available, use null.
- Choose only one intent.

Today's date is 2026-08-31.

For relative dates, convert them into actual dates.
For example:
"next Friday" should be converted to YYYY-MM-DD.
"tomorrow" should be converted to YYYY-MM-DD.


Examples:


User:
"Tell me about Manali"

Output:

{{
    "intent": "DESTINATION_INFO",
    "destination": "Manali",
    "days": null,
    "budget": null,
    "interests": [],
    "checkin": null,
    "checkout": null,
    "adults": 2
}}


User:
"Find me hotels in Goa under 5000 rupees"

Output:

{{
    "intent": "HOTEL_SEARCH",
    "destination": "Goa",
    "days": null,
    "budget": 5000,
    "interests": [],
    "checkin": null,
    "checkout": null,
    "adults": 2
}}


User:
"Find me hotels in Manali from September 15 to September 18 for 3 adults"

Output:

{{
    "intent": "HOTEL_SEARCH",
    "destination": "Manali",
    "days": null,
    "budget": null,
    "interests": [],
    "checkin": "2026-09-15",
    "checkout": "2026-09-18",
    "adults": 3
}}


User:
"Plan a 3 day backpacking trip to Manali under 20000 rupees"

Output:

{{
    "intent": "ITINERARY",
    "destination": "Manali",
    "days": 3,
    "budget": 20000,
    "interests": ["backpacking"],
    "checkin": null,
    "checkout": null,
    "adults": 2
}}


User message:

{message}
"""


    headers = {

        "Authorization": (
            f"Bearer {OPENROUTER_API_KEY}"
        ),

        "Content-Type": "application/json"

    }


    payload = {

        "model": "inclusionai/ling-3.0-flash-fin:free",

        "messages": [

            {

                "role": "user",

                "content": prompt

            }

        ],

        "temperature": 0

    }


    try:

        print(
            "\n===== AGENT ANALYSIS STARTED ====="
        )


        response = requests.post(

            OPENROUTER_URL,

            headers=headers,

            json=payload,

            timeout=30

        )


        print(
            "Status Code:",
            response.status_code
        )


        response.raise_for_status()


        data = response.json()


        content = (

            data["choices"][0]
            ["message"]
            ["content"]

        )


        print(
            "\nRaw LLM Response:"
        )

        print(content)


        # =================================
        # CLEAN LLM RESPONSE
        # =================================

        clean_content = content.strip()


        if clean_content.startswith("```json"):

            clean_content = clean_content.replace(
                "```json",
                "",
                1
            )


        elif clean_content.startswith("```"):

            clean_content = clean_content.replace(
                "```",
                "",
                1
            )


        if clean_content.endswith("```"):

            clean_content = clean_content.rsplit(
                "```",
                1
            )[0]


        clean_content = clean_content.strip()


        # =================================
        # PARSE JSON
        # =================================

        result = json.loads(
            clean_content
        )


        print(
            "\n===== AGENT ANALYSIS COMPLETE ====="
        )


        return result


    except Exception as error:

        print(
            "\n===== AGENT ANALYSIS ERROR ====="
        )

        print(error)


        return {

            "intent": (
                "GENERAL_TRAVEL_CHAT"
            ),

            "destination": None,

            "days": None,

            "budget": None,

            "interests": [],

            "checkin": None,

            "checkout": None,

            "adults": 2

        }

    # =================================
# RAG RESPONSE GENERATOR
# =================================

def generate_rag_response(
    user_message: str,
    destination: str,
    context: str
):

    """
    Generate a natural travel response
    using retrieved RAG knowledge.
    """

    prompt = f"""
You are a helpful and knowledgeable AI Travel Assistant.

Answer the user's question about the destination using
the retrieved travel knowledge provided below.

Rules:

- Give a natural conversational answer.
- Use the retrieved context as your primary source.
- Do not mention "RAG", "vector database", "chunks",
  or "retrieved context".
- Do not invent specific facts that are not supported
  by the provided knowledge.
- If the provided information is insufficient,
  clearly say so.
- Keep the answer helpful and well structured.
- Focus on the user's actual question.

Destination:
{destination}

User Question:
{user_message}

Travel Knowledge:
{context}
"""


    headers = {

        "Authorization": (
            f"Bearer {OPENROUTER_API_KEY}"
        ),

        "Content-Type": "application/json"

    }


    payload = {

        "model": "inclusionai/ling-3.0-flash-fin:free",

        "messages": [

            {
                "role": "user",
                "content": prompt
            }

        ],

        "temperature": 0.5

    }


    try:

        print(
            "\n===== RAG RESPONSE GENERATION STARTED ====="
        )


        response = requests.post(

            OPENROUTER_URL,

            headers=headers,

            json=payload,

            timeout=30

        )


        print(
            "Status Code:",
            response.status_code
        )


        response.raise_for_status()


        data = response.json()


        answer = (

            data["choices"][0]
            ["message"]
            ["content"]
        )


        print(
            "===== RAG RESPONSE GENERATION COMPLETE ====="
        )


        return answer.strip()


    except Exception as error:

        print(
            "\n===== RAG RESPONSE ERROR ====="
        )

        print(error)


        return (
            "Sorry, I couldn't generate a response "
            "from the destination information."
        )


# =================================
# AGENT ROUTER
# =================================

def route_user_message(message: str):

    """
    Analyze the user message and route it
    to the appropriate tool.
    """

    # =================================
    # STEP 1: ANALYZE USER MESSAGE
    # =================================

    analysis = analyze_user_message(
        message
    )


    intent = analysis.get(
        "intent"
    )


    destination = analysis.get(
        "destination"
    )


    print(
        "\n===== AGENT ROUTER ====="
    )

    print(
        "Intent:",
        intent
    )

    print(
        "Destination:",
        destination
    )

        # =================================
    # DESTINATION INFORMATION ROUTE
    # =================================

    if intent == "DESTINATION_INFO":

        if not destination:

            return {

                "response_type": "error",

                "message": (
                    "Please specify a destination "
                    "you want to know about."
                )

            }


        print(
            "\nRouting to Destination RAG..."
        )


        # Retrieve relevant destination knowledge

        context = get_destination_context(

            query=message,

            destination=destination,

            n_results=5
        )


        # Generate natural answer using LLM

        answer = generate_rag_response(

            user_message=message,

            destination=destination,

            context=context
        )


        return {

            "response_type": "destination_info",

            "intent": intent,

            "destination": destination,

            "message": answer

        }


    # =================================
    # WEATHER ROUTE
    # =================================

    if intent == "WEATHER_QUERY":

        if not destination:

            return {

                "response_type": "error",

                "message": (
                    "Please specify a destination "
                    "to check the weather."
                )

            }


        print(
            "\nRouting to Weather Tool..."
        )


        weather_data = get_weather(
            city=destination
        )


        return {

            "response_type": "weather",

            "intent": intent,

            "data": weather_data

        }


    # =================================
    # HOTEL SEARCH ROUTE
    # =================================

    if intent == "HOTEL_SEARCH":

        if not destination:

            return {

                "response_type": "error",

                "message": (
                    "Please specify a destination "
                    "to search for hotels."
                )

            }


        print(
            "\nRouting to Hotel Tool..."
        )


        # =================================
        # EXTRACT HOTEL PARAMETERS
        # =================================

        checkin = analysis.get(
            "checkin"
        )


        checkout = analysis.get(
            "checkout"
        )


        adults = analysis.get(
            "adults",
            2
        )


        budget = analysis.get(
            "budget"
        )


        # =================================
        # TEMPORARY DATE FALLBACK
        # =================================

        # If user doesn't specify dates,
        # use dates 15 and 18 days from today.
        # Later conversation memory will
        # handle missing information better.

        today = date.today()


        if not checkin:

            checkin = (

                today +
                timedelta(days=15)

            ).isoformat()


        if not checkout:

            checkout = (

                date.fromisoformat(
                    checkin
                )

                +

                timedelta(days=3)

            ).isoformat()


        print(
            "\nHotel Search Parameters:"
        )

        print(
            "Check-in:",
            checkin
        )

        print(
            "Check-out:",
            checkout
        )

        print(
            "Adults:",
            adults
        )

        print(
            "Budget:",
            budget
        )


        # =================================
        # CALL HOTEL TOOL
        # =================================

        hotels = search_hotels_with_prices(

            city=destination,

            checkin=checkin,

            checkout=checkout,

            adults=adults,

            limit=5,

            currency="INR"

        )


        # =================================
        # APPLY BUDGET FILTER
        # =================================

        if budget:

            hotels = [

                hotel

                for hotel in hotels

                if hotel.get(
                    "price_per_night",
                    float("inf")
                ) <= budget

            ]


        # =================================
        # RETURN STRUCTURED RESPONSE
        # =================================

        return {

            "response_type": "hotels",

            "intent": intent,

            "destination": destination,

            "checkin": checkin,

            "checkout": checkout,

            "adults": adults,

            "budget": budget,

            "data": hotels

        }


    # =================================
    # OTHER ROUTES - TEMPORARY
    # =================================

    return {

        "response_type": "analysis",

        "intent": intent,

        "data": analysis

    }


# =================================
# TEST AGENT ROUTER
# =================================
if __name__ == "__main__":

    test_message = (
        "What adventurous activities can I do in Manali?"
    )


    result = route_user_message(
        test_message
    )


    print("\n============================")

    print("FINAL AGENT RESULT:")

    print(
        json.dumps(
            result,
            indent=4
        )
    )