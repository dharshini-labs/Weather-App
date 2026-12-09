import os
import requests
from datetime import datetime

API_KEY = os.getenv("OPENWEATHER_API_KEY")

CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_weather(city):
    if not API_KEY:
        print("API key not found. Set OPENWEATHER_API_KEY before running.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(CURRENT_WEATHER_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        print("\n========== CURRENT WEATHER ==========")
        print(f"City: {data['name']}, {data['sys']['country']}")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Feels like: {data['main']['feels_like']}°C")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Weather: {data['weather'][0]['description'].title()}")
        print(f"Wind speed: {data['wind']['speed']} m/s")

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found. Check the city name and try again.")
        elif response.status_code == 401:
            print("API key is invalid or not activated yet.")
        else:
            print(f"Weather API error: {response.status_code}")

    except requests.exceptions.RequestException as error:
        print(f"Connection error: {error}")


def get_forecast(city):
    if not API_KEY:
        print("API key not found. Set OPENWEATHER_API_KEY before running.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(FORECAST_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        print("\n========== 5-DAY FORECAST ==========")

        # Show one forecast entry per day, around noon
        shown_dates = set()

        for item in data["list"]:
            forecast_time = datetime.strptime(
                item["dt_txt"], "%Y-%m-%d %H:%M:%S"
            )

            if forecast_time.hour == 12:
                date = forecast_time.strftime("%d %b %Y")
                shown_dates.add(date)

                print(f"\nDate: {date}")
                print(f"Temperature: {item['main']['temp']}°C")
                print(f"Humidity: {item['main']['humidity']}%")
                print(
                    "Weather:",
                    item["weather"][0]["description"].title()
                )

        if not shown_dates:
            print("Forecast data is not available.")

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found. Check the city name and try again.")
        elif response.status_code == 401:
            print("API key is invalid or not activated yet.")
        else:
            print(f"Forecast API error: {response.status_code}")

    except requests.exceptions.RequestException as error:
        print(f"Connection error: {error}")


def main():
    while True:
        print("\n========== WEATHER APP ==========")
        print("1. Current Weather")
        print("2. 5-Day Forecast")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            city = input("Enter city name: ").strip()
            if city:
                get_weather(city)
            else:
                print("Please enter a city name.")

        elif choice == "2":
            city = input("Enter city name: ").strip()
            if city:
                get_forecast(city)
            else:
                print("Please enter a city name.")

        elif choice == "3":
            print("Thank you for using the Weather App!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()