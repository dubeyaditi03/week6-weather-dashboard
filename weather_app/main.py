from weather_app.weather_api import WeatherAPI
from weather_app.weather_parser import WeatherParser
from weather_app.weather_display import WeatherDisplay


def main():

    api = WeatherAPI()

    print("=" * 40)
    print("      WEATHER DASHBOARD")
    print("=" * 40)

    city = input("\nEnter City Name: ")

    while True:

        current_data = api.get_current_weather(city)

        if current_data is None:

            print("\nCity not found!")

            city = input(
                "\nEnter City Name Again: "
            )

            continue

        forecast_data = api.get_forecast(city)

        weather = WeatherParser.parse_current_weather(
            current_data
        )

        forecast = WeatherParser.parse_forecast(
            forecast_data
        )

        WeatherDisplay.show_current_weather(
            weather
        )

        WeatherDisplay.show_forecast(
            forecast
        )

        print("\n")
        print("Type 'refresh' to update,")
        print("'search' for new city,")
        print("or 'quit' to exit:")

        command = input(
            "\nEnter Command: "
        ).lower()

        if command == "quit":

            print(
                "\nThank You For Using Weather Dashboard!"
            )

            break

        elif command == "search":

            city = input(
                "\nEnter New City Name: "
            )

        elif command == "refresh":

            cache = api.load_cache()

            if city.lower() in cache:
                del cache[city.lower()]
                api.save_cache(cache)

            continue

        else:

            print(
                "\nInvalid Command!"
            )

            continue


if __name__ == "__main__":
    main()