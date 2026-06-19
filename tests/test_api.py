from weather_app.weather_api import WeatherAPI


def test_weather_api():

    api = WeatherAPI()

    data = api.get_current_weather("London")

    assert data is not None

    print("API Test Passed")


if __name__ == "__main__":
    test_weather_api()