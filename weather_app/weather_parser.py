from datetime import datetime


class WeatherParser:

    @staticmethod
    def parse_current_weather(data):

        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "visibility": data.get("visibility", 0) / 1000,
            "condition": data["weather"][0]["description"].title(),
            "wind_speed": data["wind"]["speed"],
            "sunrise": datetime.fromtimestamp(
                data["sys"]["sunrise"]
            ).strftime("%H:%M"),
            "sunset": datetime.fromtimestamp(
                data["sys"]["sunset"]
            ).strftime("%H:%M"),
            "last_updated": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

    @staticmethod
    def parse_forecast(data):

        forecast = []

        added_dates = set()

        for item in data["list"]:

            date = item["dt_txt"].split(" ")[0]

            if date not in added_dates:

                added_dates.add(date)

                formatted_date = datetime.strptime(
                    date,
                    "%Y-%m-%d"
                ).strftime("%a %d %b")

                forecast.append({
                    "date": formatted_date,
                    "temp_max": item["main"]["temp_max"],
                    "temp_min": item["main"]["temp_min"],
                    "humidity": item["main"]["humidity"]
                })

            if len(forecast) == 5:
                break

        return forecast