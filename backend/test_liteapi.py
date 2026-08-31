import os
import requests
from dotenv import load_dotenv


# --------------------------------
# Load environment variables
# --------------------------------

load_dotenv()


# --------------------------------
# Get API key
# --------------------------------

API_KEY = os.getenv("LITEAPI_API_KEY")


# --------------------------------
# API endpoint
# --------------------------------

BASE_URL = "https://api.liteapi.travel/v3.0/data/hotels"


# --------------------------------
# Test hotel search
# --------------------------------

def test_hotel_search():

    print("\n===== LITEAPI HOTEL TEST =====\n")

    # Check API key
    if not API_KEY:
        print("ERROR: LITEAPI_API_KEY not found in .env")
        return

    print("API Key Loaded: True")
    print("Key Prefix:", API_KEY[:8] + "...\n")


    # --------------------------------
    # Request headers
    # --------------------------------

    headers = {
        "X-API-Key": API_KEY,
        "accept": "application/json"
    }


    # --------------------------------
    # Search parameters
    # --------------------------------

    params = {
        "countryCode": "IN",
        "cityName": "Manali"
    }


    try:

        # --------------------------------
        # API Request
        # --------------------------------

        response = requests.get(
            BASE_URL,
            headers=headers,
            params=params,
            timeout=20
        )


        # --------------------------------
        # API Debug
        # --------------------------------

        print("===== API DEBUG =====")

        print("Request URL:")
        print(response.url)

        print("\nStatus Code:")
        print(response.status_code)

        print("=====================\n")


        # Raise error if request failed
        response.raise_for_status()


        # Convert response to JSON
        data = response.json()


        # --------------------------------
        # Response Summary
        # --------------------------------

        print("===== RESPONSE SUMMARY =====\n")

        print("Response Keys:")
        print(data.keys())


        # Extract hotel list
        hotels = data.get("data", [])


        print(f"\nHotels found: {len(hotels)}\n")


        # Print only first 5 hotels
        for index, hotel in enumerate(
            hotels[:5],
            start=1
        ):

            print(f"===== HOTEL {index} =====")

            print("ID:", hotel.get("id"))
            print("Name:", hotel.get("name"))
            print("City:", hotel.get("city"))
            print("Address:", hotel.get("address"))
            print("Stars:", hotel.get("stars"))
            print("Rating:", hotel.get("rating"))
            print("Reviews:", hotel.get("reviewCount"))
            print("Main Photo:", hotel.get("main_photo"))
            print("Thumbnail:", hotel.get("thumbnail"))

            print()


        print("============================\n")


    except requests.exceptions.RequestException as error:

        print("===== ERROR =====")
        print(error)
        print("=================\n")


# --------------------------------
# Run test
# --------------------------------

if __name__ == "__main__":
    test_hotel_search()