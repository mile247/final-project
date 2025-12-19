import os
import requests
from datetime import datetime, timedelta

# ======================
# CONFIG
# ======================
API_KEY = os.getenv("WEATHER_API_KEY") #CHANGE THE (...) FOR THE API KEY
BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"

# ======================
# FETCH WEATHER DATA
# ======================
def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()

# ======================
# WEATHER LOGIC
# ======================
def analyze_weather(data):
    advice = []

    now = datetime.utcnow()
    five_hours_later = now + timedelta(hours=5)

    rain_soon = False
    windy = False
    temp = None

    for entry in data["list"]:
        forecast_time = datetime.utcfromtimestamp(entry["dt"])

        # only check next 5 hours
        if forecast_time <= five_hours_later:
            # rain check
            if "rain" in entry:
                rain_soon = True

            # wind check (>= 7 m/s ≈ windy)
            if entry["wind"]["speed"] >= 7:
                windy = True

            # first temp = current temp
            if temp is None:
                temp = entry["main"]["temp"]

    # ======================
    # OUTPUT RULES
    # ======================
    if temp >= 25:
        advice.append("Normal clothes")
    else:
        advice.append("Thick clothing or use a jacket")

    if rain_soon:
        advice.append("Bring an umbrella or raincoat")

    if windy:
        advice.append("Wear a jacket (windy)")

    return temp, advice

# ======================
# MAIN
# ======================
def main():
    if not API_KEY:
        print("ERROR: WEATHER_API_KEY not set")
        return

    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:
        data = get_weather(city)
        temp, advice = analyze_weather(data)

        print(f"\nCity: {city}")
        print(f"Current temperature: {temp}°C")
        print("Advice:")
        for item in advice:
            print(f"- {item}")

    except requests.exceptions.HTTPError:
        print("Error: City not found or API error.")

if __name__ == "__main__":
    main()
