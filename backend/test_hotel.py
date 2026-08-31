from app.tools.hotel_tool import search_hotels_with_prices


print("\n===== TESTING HOTEL PIPELINE =====\n")


hotels = search_hotels_with_prices(
    city="Manali",

    checkin="2026-09-15",

    checkout="2026-09-18",

    adults=2,

    limit=5,

    currency="INR"
)


print("\n===== CLEAN RESULTS =====\n")


if not hotels:
    print("No hotels with prices found.")

else:

    for index, hotel in enumerate(hotels):

        print(f"--- HOTEL {index + 1} ---")

        print("Name:", hotel["name"])
        print("City:", hotel["city"])
        print("Stars:", hotel["stars"])
        print("Rating:", hotel["rating"])
        print("Reviews:", hotel["reviews"])

        print("Room:", hotel["room_name"])
        print("Board:", hotel["board_name"])

        print(
            "Total Price:",
            hotel["total_price"],
            hotel["currency"]
        )

        print(
            "Price Per Night:",
            hotel["price_per_night"],
            hotel["currency"]
        )

        print(
            "Refundable:",
            hotel["refundable"]
        )

        print(
            "Image:",
            hotel["image"]
        )

        print()