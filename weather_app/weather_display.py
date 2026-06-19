class WeatherDisplay:

    @staticmethod
    def show_current_weather(weather):

        print("\n")
        print("🌤 WEATHER DASHBOARD")
        print("=" * 40)

        print(
            f"\n📍 Current Location: "
            f"{weather['city']}, "
            f"{weather['country']}"
        )

        print(
            f"🕒 Last Updated: "
            f"{weather['last_updated']}"
        )

        print("\nCurrent Weather:\n")

        print(
            f"Temperature: "
            f"{weather['temperature']}°C "
            f"(Feels like: "
            f"{weather['feels_like']}°C)"
        )

        print(
            f"Conditions: "
            f"{weather['condition']}"
        )

        print(
            f"Humidity: "
            f"{weather['humidity']}%"
        )

        print(
            f"Wind: "
            f"{weather['wind_speed']} m/s"
        )

        print(
            f"Pressure: "
            f"{weather['pressure']} hPa"
        )

        print(
            f"Visibility: "
            f"{weather['visibility']} km"
        )

        print(
            f"\nSunrise: "
            f"{weather['sunrise']}"
        )

        print(
            f"Sunset: "
            f"{weather['sunset']}"
        )

    @staticmethod
    def show_forecast(forecast):

        print("\n")
        print("5-Day Forecast:")
        print("-" * 40)

        for day in forecast:

            print(
                f"{day['date']} : "
                f"{day['temp_max']}°C / "
                f"{day['temp_min']}°C "
                f"(Humidity: "
                f"{day['humidity']}%)"
            )