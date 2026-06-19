import json
import requests

from weather_app.config import (
    API_KEY,
    CURRENT_WEATHER_URL,
    FORECAST_URL,
    CACHE_FILE
)


class WeatherAPI:

    def load_cache(self):
        try:
            with open(CACHE_FILE, "r") as file:
                return json.load(file)
        except:
            return {}

    def save_cache(self, data):
        with open(CACHE_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def get_current_weather(self, city):

        cache = self.load_cache()

        if city.lower() in cache:
            print("\nAPI Status: Using cached data\n")
            return cache[city.lower()]

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(
            CURRENT_WEATHER_URL,
            params=params
        )

        if response.status_code == 200:

            data = response.json()

            cache[city.lower()] = data

            self.save_cache(cache)

            return data

        return None

    def get_forecast(self, city):

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(
            FORECAST_URL,
            params=params
        )

        if response.status_code == 200:
            return response.json()

        return None