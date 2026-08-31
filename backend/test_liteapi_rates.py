import os
import requests
from dotenv import load_dotenv


# --------------------------------
# Load environment variables
# --------------------------------

load_dotenv()


# --------------------------------
# API Key
# --------------------------------

API_KEY = os.getenv("LITEAPI_API_KEY")


# --------------------------------
# Rates API Endpoint
# --------------------------------

BASE_URL = (
    "https://api.liteapi.travel/v3.0/hotels/rates"
)


# --------------------------------
# Helper: Print Structure Safely
# --------------------------------

def print_structure(data, indent=0, max_depth=3):

    prefix = " " * indent

    # Stop deep nesting
    if max_depth <= 0:
        print(prefix + "...")
        return


    # Dictionary
    if isinstance(data, dict):

        print(prefix + "Dictionary Keys:")

        for key, value in data.items():

            if isinstance(value, dict):

                print(
                    prefix
                    + f"- {key}: DICT"
                )

                print_structure(
                    value,
                    indent + 4,
                    max_depth - 1
                )


            elif isinstance(value, list):

                print(
                    prefix
                    + f"- {key}: LIST "
                    + f"(length={len(value)})"
                )

                # Only inspect structure of first item
                if value:

                    first_item = value[0]

                    print(
                        prefix
                        + "  First item:"
                    )

                    print_structure(
                        first_item,
                        indent + 4,
                        max_depth - 1
                    )


            else:

                # Print simple values only
                print(
                    prefix
                    + f"- {key}: "
                    + f"{value}"
                )


    # List
    elif isinstance(data, list):

        print(
            prefix
            + f"List (length={len(data)})"
        )

        if data:

            print(
                prefix
                + "First item structure:"
            )

            print_structure(
                data[0],
                indent + 4,
                max_depth - 1
            )


    # Simple value
    else:

        print(
            prefix
            + str(data)
        )


# --------------------------------
# Test Hotel Rates
# --------------------------------

def test_hotel_rates():

    print(
        "\n===== LITEAPI HOTEL RATES TEST =====\n"
    )


    # --------------------------------
    # Check API Key
    # --------------------------------

    if not API_KEY:

        print(
            "ERROR: LITEAPI_API_KEY "
            "not found in .env"
        )

        return


    print("API Key Loaded: True")

    print(
        "Key Prefix:",
        API_KEY[:8] + "...\n"
    )


    # --------------------------------
    # Headers
    # --------------------------------

    headers = {

        "X-API-Key": API_KEY,

        "Content-Type":
        "application/json",

        "Accept":
        "application/json"

    }


    # --------------------------------
    # Request Body
    # --------------------------------

    payload = {

        "hotelIds": [
            "lp4b1f4"
        ],

        "occupancies": [
            {
                "adults": 2
            }
        ],

        "currency": "INR",

        "guestNationality": "IN",

        "checkin": "2026-09-15",

        "checkout": "2026-09-18"

    }


    try:


        # --------------------------------
        # API Request
        # --------------------------------

        response = requests.post(

            BASE_URL,

            headers=headers,

            json=payload,

            timeout=30

        )


        # --------------------------------
        # API Debug
        # --------------------------------

        print(
            "===== API DEBUG ====="
        )

        print(
            "Status Code:",
            response.status_code
        )

        print(
            "\n=====================\n"
        )


        # --------------------------------
        # Raise Error
        # --------------------------------

        response.raise_for_status()


        # --------------------------------
        # Convert JSON
        # --------------------------------

        data = response.json()


        # =================================
        # RESPONSE STRUCTURE ONLY
        # =================================

        print(
            "===== RESPONSE STRUCTURE =====\n"
        )


        print_structure(
            data,
            max_depth=5
        )


        print(
            "\n================================"
        )

        print(
            "END OF RESPONSE STRUCTURE"
        )

        print(
            "================================\n"
        )


    # --------------------------------
    # Error Handling
    # --------------------------------

    except requests.exceptions.RequestException as error:


        print(
            "\n===== ERROR ====="
        )

        print(
            "Error:",
            error
        )


        if (

            hasattr(
                error,
                "response"
            )

            and error.response is not None

        ):

            print(
                "\nStatus Code:",
                error.response.status_code
            )

            # Limit error response too
            print(
                "\nAPI Response Preview:"
            )

            print(
                error.response.text[:2000]
            )


        print(
            "\n=================\n"
        )


# --------------------------------
# Run Test
# --------------------------------

if __name__ == "__main__":

    test_hotel_rates()