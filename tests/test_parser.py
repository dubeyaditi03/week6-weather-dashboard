from weather_app.weather_parser import WeatherParser


def test_parser():

    sample_data = {
        "name": "London",
        "sys": {
            "country": "GB",
            "sunrise": 1700000000,
            "sunset": 1700040000
        },
        "main": {
            "temp": 20,
            "feels_like": 18,
            "humidity": 70,
            "pressure": 1012
        },
        "visibility": 10000,
        "weather": [
            {"description": "clear sky"}
        ],
        "wind": {
            "speed": 5
        }
    }

    weather = WeatherParser.parse_current_weather(
        sample_data
    )

    assert weather["city"] == "London"

    print("Parser Test Passed")


if __name__ == "__main__":
    test_parser()