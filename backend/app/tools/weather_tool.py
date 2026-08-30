import requests


# --------------------------------
# Weather code descriptions
# --------------------------------

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Heavy rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}


# --------------------------------
# Known travel destination hints
#
# This is NOT the weather data.
# These hints only help resolve ambiguous
# geographical names returned by geocoding.
# --------------------------------

LOCATION_HINTS = {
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
    "leh": {
        "state": "Ladakh",
        "country": "India"
    },
    "rishikesh": {
        "state": "Uttarakhand",
        "country": "India"
    },
    "nainital": {
        "state": "Uttarakhand",
        "country": "India"
    },
    "mussoorie": {
        "state": "Uttarakhand",
        "country": "India"
    }
}


# --------------------------------
# Location resolver
# --------------------------------

def resolve_location(
    city: str,
    state: str | None = None,
    country: str = "India"
):
    """
    Resolve a city into the most appropriate
    geographical location returned by Open-Meteo.

    Uses:
    1. User-provided state
    2. Known destination hints
    3. Country matching
    4. Result scoring
    """

    city_clean = city.strip()
    city_lower = city_clean.lower()

    # --------------------------------
    # Apply known location hint
    # --------------------------------

    location_hint = LOCATION_HINTS.get(
        city_lower,
        {}
    )

    if state is None:
        state = location_hint.get("state")

    if not country:
        country = location_hint.get(
            "country",
            "India"
        )

    # --------------------------------
    # Search Open-Meteo Geocoding API
    # --------------------------------

    geocoding_url = (
        "https://geocoding-api.open-meteo.com/v1/search"
    )

    geocoding_params = {
        "name": city_clean,
        "count": 10,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        geocoding_url,
        params=geocoding_params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    results = data.get(
        "results",
        []
    )

    if not results:
        return {
            "error": f"Location '{city}' not found."
        }

    # --------------------------------
    # Normalize requested values
    # --------------------------------

    country_lower = (
        country.strip().lower()
        if country
        else None
    )

    state_lower = (
        state.strip().lower()
        if state
        else None
    )

    # --------------------------------
    # Score every result
    # --------------------------------

    scored_results = []

    for result in results:

        score = 0

        result_name = (
            result.get("name", "")
            .strip()
            .lower()
        )

        result_country = (
            result.get("country", "")
            .strip()
            .lower()
        )

        result_state = (
            result.get("admin1", "")
            .strip()
            .lower()
        )

        # Exact city match
        if result_name == city_lower:
            score += 100

        # Country match
        if (
            country_lower
            and result_country == country_lower
        ):
            score += 50

        # State match
        if (
            state_lower
            and result_state == state_lower
        ):
            score += 200

        # Prefer larger / more important locations
        population = result.get(
            "population",
            0
        ) or 0

        # Small population bonus
        if population > 0:
            score += min(
                population / 100000,
                20
            )

        scored_results.append(
            (score, result)
        )

    # --------------------------------
    # Sort by highest score
    # --------------------------------

    scored_results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    location = scored_results[0][1]

    # --------------------------------
    # Location Debug
    # --------------------------------

    print("\n===== LOCATION RESOLVER DEBUG =====")

    print("Requested city:", city)
    print("Requested state:", state)
    print("Requested country:", country)

    print("\nAvailable results:")

    for score, result in scored_results:

        print(
            f"{result.get('name')} | "
            f"{result.get('admin1')} | "
            f"{result.get('country')} | "
            f"Score: {round(score, 2)}"
        )

    print("\nSelected location:")

    print(
        f"{location.get('name')} | "
        f"{location.get('admin1')} | "
        f"{location.get('country')}"
    )

    print(
        f"Coordinates: "
        f"{location.get('latitude')}, "
        f"{location.get('longitude')}"
    )

    print("===================================\n")

    return location


# --------------------------------
# Weather Tool
# --------------------------------

def get_weather(
    city: str,
    state: str | None = None,
    country: str = "India"
):
    """
    Fetch current weather information.

    Flow:

    City
      ↓
    Location Resolver
      ↓
    Latitude + Longitude
      ↓
    Open-Meteo Weather API
      ↓
    Clean Weather Data
    """

    # --------------------------------
    # Step 1: Resolve location
    # --------------------------------

    location = resolve_location(
        city=city,
        state=state,
        country=country
    )

    if location.get("error"):
        return location

    latitude = location["latitude"]
    longitude = location["longitude"]

    # --------------------------------
    # Step 2: Fetch weather
    # --------------------------------

    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
    )

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "precipitation",
            "weather_code",
            "wind_speed_10m"
        ]
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=10
    )

    weather_response.raise_for_status()

    weather_data = weather_response.json()

    current = weather_data.get(
        "current",
        {}
    )

    # --------------------------------
    # Step 3: Weather description
    # --------------------------------

    weather_code = current.get(
        "weather_code"
    )

    weather_description = WEATHER_CODES.get(
        weather_code,
        "Unknown weather condition"
    )

    # --------------------------------
    # Step 4: Return clean data
    # --------------------------------

    return {
        "location": location.get("name"),
        "state": location.get("admin1"),
        "country": location.get("country"),

        "latitude": latitude,
        "longitude": longitude,

        "temperature": current.get(
            "temperature_2m"
        ),

        "feels_like": current.get(
            "apparent_temperature"
        ),

        "humidity": current.get(
            "relative_humidity_2m"
        ),

        "precipitation": current.get(
            "precipitation"
        ),

        "weather_code": weather_code,

        "weather_description": weather_description,

        "wind_speed": current.get(
            "wind_speed_10m"
        )
    }