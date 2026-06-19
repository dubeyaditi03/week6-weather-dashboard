from weather_app.weather_display import WeatherDisplay


def test_display():

    sample_weather = {
        "city": "London",
        "country": "GB",
        "temperature": 20,
        "feels_like": 18,
        "humidity": 70,
        "pressure": 1012,
        "visibility": 10,
        "condition": "Clear Sky",
        "wind_speed": 5,
        "sunrise": "06:00",
        "sunset": "18:00",
        "last_updated": "2026-06-19 10:00:00"
    }

    WeatherDisplay.show_current_weather(
        sample_weather
    )

    print("Display Test Passed")


if __name__ == "__main__":
    test_display()