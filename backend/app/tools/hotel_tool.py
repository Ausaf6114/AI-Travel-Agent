import os
import requests
from dotenv import load_dotenv
from datetime import datetime


# =================================
# LOAD ENVIRONMENT VARIABLES
# =================================

load_dotenv()


LITEAPI_API_KEY = os.getenv(
    "LITEAPI_API_KEY"
)


# =================================
# LITEAPI ENDPOINTS
# =================================

HOTEL_SEARCH_URL = (
    "https://api.liteapi.travel/v3.0/data/hotels"
)

HOTEL_RATES_URL = (
    "https://api.liteapi.travel/v3.0/hotels/rates"
)


# =================================
# COMMON HEADERS
# =================================

HEADERS = {
    "X-API-Key": LITEAPI_API_KEY,
    "Content-Type": "application/json",
    "Accept": "application/json"
}


# =================================
# SEARCH HOTELS
# =================================

def search_hotels(
    city: str,
    limit: int = 5,
    country_code: str = "IN"
):
    """
    Search hotels using LiteAPI.

    Returns hotel information such as:
    - Hotel ID
    - Name
    - Address
    - Star rating
    - Guest rating
    - Reviews
    - Photos
    """

    print("\n===== HOTEL SEARCH DEBUG =====")

    print("City:", city)
    print("Country Code:", country_code)

    response = None

    try:

        # ---------------------------------
        # Search Request
        # ---------------------------------

        params = {
            "countryCode": country_code,
            "cityName": city,
            "limit": limit
        }

        print("Request Params:", params)

        response = requests.get(
            HOTEL_SEARCH_URL,
            headers=HEADERS,
            params=params,
            timeout=30
        )

        print(
            "Status Code:",
            response.status_code
        )

        response.raise_for_status()

        data = response.json()

        hotels = data.get(
            "data",
            []
        )

        print(
            "Hotels Found:",
            len(hotels)
        )

        print(
            "==============================\n"
        )

        return hotels[:limit]


    except requests.exceptions.RequestException as error:

        print(
            "\n===== HOTEL SEARCH ERROR ====="
        )

        print(error)

        if response is not None:

            print("\nAPI Response:")

            try:
                print(
                    response.json()
                )
            except ValueError:
                print(
                    response.text
                )

        print(
            "================================\n"
        )

        return []


# =================================
# GET HOTEL RATES
# =================================

def get_hotel_rates(
    hotel_ids: list[str],
    checkin: str,
    checkout: str,
    adults: int = 2,
    currency: str = "INR",
    guest_nationality: str = "IN"
):
    """
    Fetch live hotel rates.

    Returns raw rate information from LiteAPI.
    """

    print("\n===== HOTEL RATES DEBUG =====")

    print("Hotel IDs:", hotel_ids)

    payload = {
        "hotelIds": hotel_ids,

        "occupancies": [
            {
                "adults": adults
            }
        ],

        "currency": currency,

        "guestNationality": guest_nationality,

        "checkin": checkin,

        "checkout": checkout
    }

    response = None

    try:

        response = requests.post(
            HOTEL_RATES_URL,
            headers=HEADERS,
            json=payload,
            timeout=60
        )

        print(
            "Status Code:",
            response.status_code
        )

        response.raise_for_status()

        data = response.json()

        print(
            "Rate Results:",
            len(data.get("data", []))
        )

        print(
            "=============================\n"
        )

        return data.get(
            "data",
            []
        )


    except requests.exceptions.RequestException as error:

        print(
            "\n===== HOTEL RATES ERROR ====="
        )

        print(error)

        if response is not None:

            print("\nAPI Response:")

            try:
                print(
                    response.json()
                )
            except ValueError:
                print(
                    response.text
                )

        print(
            "================================\n"
        )

        return []


# =================================
# EXTRACT BEST HOTEL OFFER
# =================================

def extract_best_offer(rate_data: dict):
    """
    Extract the cheapest valid offer
    from all available room types.
    """

    room_types = rate_data.get(
        "roomTypes",
        []
    )

    best_offer = None

    for room_type in room_types:

        # ---------------------------------
        # Get main offer price
        # ---------------------------------

        price_data = room_type.get(
            "offerRetailRate",
            {}
        )

        amount = price_data.get(
            "amount"
        )

        currency = price_data.get(
            "currency",
            "INR"
        )

        # Skip invalid prices

        if amount is None:
            continue

        # ---------------------------------
        # Get first rate
        # ---------------------------------

        rates = room_type.get(
            "rates",
            []
        )

        if not rates:
            continue

        rate = rates[0]

        room_name = rate.get(
            "name",
            "Standard Room"
        )

        board_name = rate.get(
            "boardName",
            "Not specified"
        )

        max_occupancy = rate.get(
            "maxOccupancy"
        )

        # ---------------------------------
        # Cancellation Information
        # ---------------------------------

        cancellation = rate.get(
            "cancellationPolicies",
            {}
        )

        refundable_tag = cancellation.get(
            "refundableTag"
        )

        refundable = (
            refundable_tag == "RFN"
        )

        # ---------------------------------
        # Build clean offer
        # ---------------------------------

        offer = {
            "room_name": room_name,

            "board_name": board_name,

            "max_occupancy": max_occupancy,

            "total_price": amount,

            "currency": currency,

            "refundable": refundable,

            "payment_type": (
                room_type.get(
                    "paymentTypes",
                    [None]
                )[0]
            )
        }

        # ---------------------------------
        # Keep Cheapest Offer
        # ---------------------------------

        if best_offer is None:

            best_offer = offer

        elif (
            offer["total_price"]
            < best_offer["total_price"]
        ):

            best_offer = offer

    return best_offer


# =================================
# SEARCH HOTELS WITH LIVE PRICES
# =================================

def search_hotels_with_prices(
    city: str,
    checkin: str,
    checkout: str,
    adults: int = 2,
    limit: int = 5,
    currency: str = "INR",
    country_code: str = "IN"
):
    """
    Complete hotel search pipeline.

    City
      ↓
    Search Hotels
      ↓
    Get Hotel IDs
      ↓
    Fetch Live Rates
      ↓
    Match Hotels + Rates
      ↓
    Return Clean Results
    """

    print("\n================================")
    print("HOTEL SEARCH PIPELINE STARTED")
    print("================================\n")

    # =================================
    # STEP 1: SEARCH HOTELS
    # =================================

    hotels = search_hotels(
        city=city,
        limit=limit,
        country_code=country_code
    )

    if not hotels:

        print("No hotels found.")

        return []


    # =================================
    # STEP 2: EXTRACT HOTEL IDS
    # =================================

    hotel_ids = []

    for hotel in hotels:

        hotel_id = hotel.get("id")

        if hotel_id:

            hotel_ids.append(
                hotel_id
            )


    print("\nSelected Hotel IDs:")
    print(hotel_ids)


    if not hotel_ids:

        print(
            "\nNo hotel IDs found in search response."
        )

        print(
            "First hotel object for debugging:"
        )

        print(hotels[0])

        return []


    # =================================
    # STEP 3: FETCH LIVE RATES
    # =================================

    rates_data = get_hotel_rates(
        hotel_ids=hotel_ids,
        checkin=checkin,
        checkout=checkout,
        adults=adults,
        currency=currency
    )


    if not rates_data:

        print(
            "\nNo live rates found."
        )

        return []


    # =================================
    # STEP 4: CREATE RATE MAP
    # =================================

    rates_map = {}

    for rate_data in rates_data:

        hotel_id = rate_data.get(
            "hotelId"
        )

        if hotel_id:

            rates_map[
                hotel_id
            ] = rate_data


    # =================================
    # STEP 5: CALCULATE NUMBER OF NIGHTS
    # =================================

    checkin_date = datetime.strptime(
        checkin,
        "%Y-%m-%d"
    )

    checkout_date = datetime.strptime(
        checkout,
        "%Y-%m-%d"
    )

    nights = (
        checkout_date
        - checkin_date
    ).days


    if nights <= 0:
        nights = 1


    # =================================
    # STEP 6: COMBINE HOTEL + RATE DATA
    # =================================

    final_hotels = []

    for hotel in hotels:

        hotel_id = hotel.get("id")

        rate_data = rates_map.get(
            hotel_id
        )

        if not rate_data:
            continue


        # ---------------------------------
        # Extract Best Offer
        # ---------------------------------

        best_offer = extract_best_offer(
            rate_data
        )

        if not best_offer:
            continue


        # ---------------------------------
        # Calculate Price Per Night
        # ---------------------------------

        total_price = best_offer[
            "total_price"
        ]

        price_per_night = round(
            total_price / nights,
            2
        )


        # ---------------------------------
        # Extract Image
        # ---------------------------------

        main_photo = hotel.get(
            "main_photo"
        )

        if not main_photo:

            main_photo = hotel.get(
                "thumbnail"
            )


        # ---------------------------------
        # Build Final Hotel Object
        # ---------------------------------

        clean_hotel = {

            "hotel_id": hotel_id,

            "name": hotel.get(
                "name",
                "Unknown Hotel"
            ),

            "city": hotel.get(
                "city"
            ),

            "address": hotel.get(
                "address"
            ),

            "stars": hotel.get(
                "stars",
                0
            ),

            "rating": hotel.get(
                "rating"
            ),

            "reviews": hotel.get(
                "reviews"
            ),

            "image": main_photo,

            "room_name": best_offer[
                "room_name"
            ],

            "board_name": best_offer[
                "board_name"
            ],

            "max_occupancy": best_offer[
                "max_occupancy"
            ],

            "total_price": total_price,

            "price_per_night": price_per_night,

            "currency": best_offer[
                "currency"
            ],

            "refundable": best_offer[
                "refundable"
            ],

            "payment_type": best_offer[
                "payment_type"
            ]
        }

        final_hotels.append(
            clean_hotel
        )


    # =================================
    # STEP 7: SORT BY PRICE
    # =================================

    final_hotels.sort(
        key=lambda hotel: hotel[
            "total_price"
        ]
    )


    # =================================
    # DEBUG SUMMARY
    # =================================

    print("\n===== FINAL HOTEL RESULTS =====")

    for index, hotel in enumerate(
        final_hotels
    ):

        print(
            f"\n--- HOTEL {index + 1} ---"
        )

        print(
            "Name:",
            hotel["name"]
        )

        print(
            "Rating:",
            hotel["rating"]
        )

        print(
            "Room:",
            hotel["room_name"]
        )

        print(
            "Total Price:",
            hotel["total_price"],
            hotel["currency"]
        )

        print(
            "Price/Night:",
            hotel["price_per_night"]
        )


    print(
        "\n================================\n"
    )

    return final_hotels