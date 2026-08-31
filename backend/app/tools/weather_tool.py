import os
import requests
from dotenv import load_dotenv


# =================================
# LOAD ENVIRONMENT VARIABLES
# =================================

load_dotenv()


WEATHER_API_KEY = os.getenv(
    "WEATHER_API_KEY"
)


# =================================
# WEATHER TOOL
# =================================

def get_weather(
    city: str,
    days: int = 3
):
    """
    Fetch current weather and forecast
    for a destination using WeatherAPI.

    Flow:

    City
      ↓
    WeatherAPI Location Resolution
      ↓
    Current Weather
      +
    Forecast
      ↓
    Clean Weather Data
    """

    if not WEATHER_API_KEY:

        return {
            "error": (
                "WEATHER_API_KEY is missing "
                "from environment variables."
            )
        }


    print("\n===== WEATHER TOOL STARTED =====")

    print("Destination:", city)


    # =================================
    # API REQUEST
    # =================================

    url = (
        "https://api.weatherapi.com/v1/forecast.json"
    )


    params = {

        "key": WEATHER_API_KEY,

        "q": city,

        "days": days,

        "aqi": "no",

        "alerts": "no"

    }


    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )


        print(
            "Status Code:",
            response.status_code
        )


        response.raise_for_status()


        data = response.json()


    except requests.exceptions.RequestException as error:

        print(
            "\n===== WEATHER API ERROR ====="
        )

        print(error)

        return {
            "error": (
                "Unable to fetch weather data."
            )
        }


    # =================================
    # EXTRACT DATA
    # =================================

    location = data.get(
        "location",
        {}
    )


    current = data.get(
        "current",
        {}
    )


    forecast_days = (
        data.get(
            "forecast",
            {}
        )
        .get(
            "forecastday",
            []
        )
    )


    # =================================
    # CLEAN FORECAST
    # =================================

    clean_forecast = []


    for day_data in forecast_days:

        day = day_data.get(
            "day",
            {}
        )


        condition = day.get(
            "condition",
            {}
        )


        clean_forecast.append({

            "date": day_data.get(
                "date"
            ),

            "max_temperature": day.get(
                "maxtemp_c"
            ),

            "min_temperature": day.get(
                "mintemp_c"
            ),

            "average_temperature": day.get(
                "avgtemp_c"
            ),

            "condition": condition.get(
                "text"
            ),

            "rain_chance": day.get(
                "daily_chance_of_rain"
            ),

            "max_wind_kph": day.get(
                "maxwind_kph"
            )

        })


    # =================================
    # RETURN CLEAN DATA
    # =================================

    weather_result = {

        "location": location.get(
            "name"
        ),

        "region": location.get(
            "region"
        ),

        "country": location.get(
            "country"
        ),


        "current_weather": {

            "temperature": current.get(
                "temp_c"
            ),

            "feels_like": current.get(
                "feelslike_c"
            ),

            "condition": (
                current.get(
                    "condition",
                    {}
                )
                .get(
                    "text"
                )
            ),

            "humidity": current.get(
                "humidity"
            ),

            "precipitation_mm": current.get(
                "precip_mm"
            ),

            "wind_kph": current.get(
                "wind_kph"
            )

        },


        "forecast": clean_forecast

    }


    print(
        "\n===== WEATHER TOOL COMPLETE ====="
    )


    return weather_result