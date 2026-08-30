from app.services.vector_store import search_knowledge
from app.services.llm_service import generate_llm_response
from app.tools.weather_tool import get_weather


def generate_itinerary(
    destination: str,
    budget: int,
    days: int,
    interests: str | None = None,
    travel_style: str | None = None
):

    # -----------------------------
    # RAG: Retrieve travel knowledge
    # -----------------------------

    search_query = f"""
Travel information about {destination}.
Interests: {interests or "general travel"}.
Travel style: {travel_style or "general"}.
"""

    rag_results = search_knowledge(
        search_query,
        n_results=3
    )

    # -----------------------------
    # Extract retrieved documents
    # -----------------------------

    retrieved_documents = rag_results.get(
        "documents",
        [[]]
    )[0]

    # -----------------------------
    # RAG Debugging
    # -----------------------------

    print("\n===== RAG DEBUG =====")
    print("Search Query:")
    print(search_query)

    print("\nRetrieved Documents:")

    for index, document in enumerate(retrieved_documents):
        print(f"\n--- Result {index + 1} ---")
        print(document)

    print("\n=====================\n")

    # -----------------------------
    # Combine RAG context
    # -----------------------------

    travel_context = "\n\n".join(
        retrieved_documents
    )

    # -----------------------------
    # Weather Tool
    # -----------------------------

    try:
        weather_data = get_weather(destination)

        print("\n===== WEATHER DEBUG =====")

        for key, value in weather_data.items():
            print(f"{key}: {value}")

        print("=========================\n")

        # Check if weather tool returned an error
        if weather_data.get("error"):
            weather_context = (
                "Live weather information is currently unavailable."
            )

        else:
            weather_context = f"""
Current weather information for {weather_data.get("location")}:

State: {weather_data.get("state")}
Country: {weather_data.get("country")}

Temperature: {weather_data.get("temperature")}°C
Feels Like: {weather_data.get("feels_like")}°C
Humidity: {weather_data.get("humidity")}%
Precipitation: {weather_data.get("precipitation")} mm
Weather: {weather_data.get("weather_description")}
Wind Speed: {weather_data.get("wind_speed")} km/h
"""

    except Exception as error:

        print("\n===== WEATHER ERROR =====")
        print(error)
        print("=========================\n")

        # Don't fail the entire itinerary
        # if the weather API fails
        weather_context = (
            "Live weather information is currently unavailable."
        )

    # -----------------------------
    # User prompt
    # -----------------------------

    prompt = f"""
Create a personalized travel itinerary.

Use the travel knowledge context and live weather
information below when relevant.

Do not blindly copy the information.
Use it as supporting context while creating a practical,
realistic and personalized itinerary.

==============================
TRAVEL KNOWLEDGE CONTEXT
==============================

{travel_context}

==============================
LIVE WEATHER INFORMATION
==============================

{weather_context}

==============================
USER TRIP DETAILS
==============================

Destination: {destination}
Total Budget: ₹{budget}
Number of Days: {days}
Interests: {interests or "Not specified"}
Travel Style: {travel_style or "Not specified"}

==============================
TASK
==============================

Create a practical and realistic day-by-day itinerary.

For each day include:

- Morning activity
- Afternoon activity
- Evening activity
- Food recommendation

Also include:

- Estimated budget breakdown
- Important travel tips

==============================
WEATHER INSTRUCTIONS
==============================

Use the live weather information when planning activities.

For example:

- Avoid outdoor activities during heavy rain.
- Consider temperature when recommending clothing.
- Consider wind conditions for adventure activities.
- Suggest indoor alternatives if weather conditions are poor.
- Do not claim that current weather predicts future weather
  for every day of the trip.

==============================
IMPORTANT INSTRUCTIONS
==============================

- Respect the user's budget.
- Match recommendations to travel style.
- Prioritize the user's interests.
- Avoid unrealistic schedules.
- Use retrieved travel knowledge when useful.
- Use weather information when relevant.
- Clearly structure the response using Markdown.
- Keep recommendations practical and realistic.

Keep the response useful, practical and personalized.
"""

    # -----------------------------
    # System prompt
    # -----------------------------

    system_prompt = """
You are an intelligent AI travel planning assistant.

You create realistic and personalized travel plans.

You can use multiple sources of information including:

- Travel knowledge retrieved through RAG
- Live weather information
- User preferences and constraints

Use these sources intelligently.

Do not blindly copy retrieved information.
Reason about the information and create the best possible
travel itinerary.

Always answer the user's travel planning request directly.

If live weather information is unavailable, continue planning
using the available travel knowledge and user preferences.
"""

    # -----------------------------
    # Generate LLM response
    # -----------------------------

    return generate_llm_response(
        prompt=prompt,
        system_prompt=system_prompt
    )