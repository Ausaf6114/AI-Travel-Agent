from app.tools.weather_tool import get_weather


weather = get_weather(
    city="Manali",
    state="Himachal Pradesh",
    country="India"
)


print("\n===== WEATHER TOOL TEST =====\n")

for key, value in weather.items():
    print(f"{key}: {value}")

print("\n=============================")