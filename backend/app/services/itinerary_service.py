from app.services.vector_store import search_knowledge
from app.services.llm_service import generate_llm_response
from app.tools.weather_tool import get_weather


# =================================
# KNOWN DESTINATION LOCATIONS
# Helps resolve ambiguous city names
# =================================

DESTINATION_LOCATIONS = {
    "manali": {
        "state": "Himachal Pradesh",
        "country": "India"
    },
    "shimla": {
        "state": "Himachal Pradesh",
        "country": "India"
    },
    "kasol": {
        "state": "Himachal Pradesh",
        "country": "India"
    },
    "dharamshala": {
        "state": "Himachal Pradesh",
        "country": "India"
    },
    "goa": {
        "state": "Goa",
        "country": "India"
    },
    "jaipur": {
        "state": "Rajasthan",
        "country": "India"
    },
    "udaipur": {
        "state": "Rajasthan",
        "country": "India"
    },
    "leh": {
        "state": "Ladakh",
        "country": "India"
    }
}


def generate_itinerary(
    destination: str,
    budget: int,
    days: int,
    interests: str | None = None,
    travel_style: str | None = None
):

    # =================================
    # STEP 1: RAG KNOWLEDGE RETRIEVAL
    # =================================

    search_query = f"""
Travel information about {destination}.
Interests: {interests or "general travel"}.
Travel style: {travel_style or "general"}.
"""

    rag_results = search_knowledge(
        search_query,
        n_results=3
    )

    retrieved_documents = rag_results.get(
        "documents",
        [[]]
    )[0]

    # =================================
    # RAG DEBUG
    # =================================

    print("\n===== RAG DEBUG =====")

    print("Search Query:")
    print(search_query)

    print("\nRetrieved Documents:")

    for index, document in enumerate(retrieved_documents):
        print(f"\n--- Result {index + 1} ---")
        print(document)

    print("\n=====================\n")

    travel_context = "\n\n".join(
        retrieved_documents
    )

    # =================================
    # STEP 2: GET DESTINATION LOCATION
    # =================================

    destination_info = DESTINATION_LOCATIONS.get(
        destination.strip().lower(),
        {}
    )

    destination_state = destination_info.get(
        "state"
    )

    destination_country = destination_info.get(
        "country",
        "India"
    )

    # =================================
    # STEP 3: GET LIVE WEATHER
    # =================================

    weather_data = get_weather(
        city=destination,
        state=destination_state,
        country=destination_country
    )

    # =================================
    # WEATHER DEBUG
    # =================================

    print("\n===== WEATHER DEBUG =====")

    for key, value in weather_data.items():
        print(f"{key}: {value}")

    print("=========================\n")

    # =================================
    # STEP 4: FORMAT WEATHER CONTEXT
    # =================================

    if weather_data.get("error"):

        weather_context = """
Live weather information is currently unavailable.

Do not make weather-specific assumptions.
"""

    else:

        weather_context = f"""
Location: {weather_data.get("location")}
State: {weather_data.get("state")}
Country: {weather_data.get("country")}

Temperature: {weather_data.get("temperature")}°C
Feels Like: {weather_data.get("feels_like")}°C

Weather Condition:
{weather_data.get("weather_description")}

Humidity:
{weather_data.get("humidity")}%

Precipitation:
{weather_data.get("precipitation")} mm

Wind Speed:
{weather_data.get("wind_speed")} km/h
"""

    # =================================
    # STEP 5: BUILD LLM PROMPT
    # =================================

    prompt = f"""
Create a personalized travel itinerary.

Use the travel knowledge context and live weather
information below when relevant.

Do not blindly copy retrieved information.
Use it as supporting knowledge while creating
a practical and realistic itinerary.

================================
TRAVEL KNOWLEDGE CONTEXT
================================

{travel_context}


================================
LIVE WEATHER INFORMATION
================================

{weather_context}


================================
USER TRIP DETAILS
================================

Destination: {destination}

Total Budget: ₹{budget}

Number of Days: {days}

Interests:
{interests or "Not specified"}

Travel Style:
{travel_style or "Not specified"}


================================
TASK
================================

Create a practical and realistic
day-by-day travel itinerary.

For each day include:

- Morning activity
- Afternoon activity
- Evening activity
- Food recommendation

Also include:

- Estimated budget breakdown
- Important travel tips


IMPORTANT INSTRUCTIONS

- Respect the user's budget.
- Match recommendations to travel style.
- Prioritize the user's interests.
- Avoid unrealistic schedules.
- Use retrieved travel knowledge when useful.
- Consider the live weather information when
  recommending outdoor activities.
- If current weather conditions make an activity
  unsuitable, suggest a practical alternative.
- Do not claim future weather predictions unless
  future forecast data is explicitly provided.
- Clearly structure the response using Markdown.

Keep the response useful,
practical and personalized.
"""

    # =================================
    # STEP 6: SYSTEM PROMPT
    # =================================

    system_prompt = """
You are an intelligent AI travel planning assistant.

You create realistic and personalized travel plans.

You have access to:

1. Retrieved travel knowledge using RAG.
2. Live weather information from an external API.

Use both sources when relevant.

Apply reasoning and common sense when planning.

If live weather information is available,
consider it when recommending activities.

Important:
Current weather is not a future weather forecast.
Do not assume the same weather will continue for
the entire trip.

Always answer the user's travel planning
request directly.

Your response should be practical,
well structured and personalized.
"""

    # =================================
    # STEP 7: GENERATE LLM RESPONSE
    # =================================

    return generate_llm_response(
        prompt=prompt,
        system_prompt=system_prompt
    )