# Weather Dashboard Application

## Project Description

Weather Dashboard Application is a Python-based application developed using API Integration, External Libraries, JSON Processing, File Handling, and Modular Programming.

The system allows users to search weather information for different cities, view current weather conditions, display a 5-day forecast, refresh weather data, and manage cached weather records efficiently.

The project demonstrates the practical use of API Integration, JSON data processing, environment variables, file handling, modular programming, and data persistence.

---

## Features

* Search Weather by City Name
* View Current Weather Information
* View 5-Day Weather Forecast
* Display Temperature and Feels Like Temperature
* Display Weather Conditions
* Display Humidity Information
* Display Wind Speed
* Display Atmospheric Pressure
* Display Visibility Information
* Display Sunrise and Sunset Timings
* Search New City
* Refresh Weather Data
* Cache Weather Responses
* Error Handling
* API Integration
* JSON Data Processing

---

## Technologies Used

* Python
* OpenWeatherMap API
* Requests Library
* Python-Dotenv
* JSON File Handling
* VS Code
* GitHub

---

## How To Run

1. Open the project folder in VS Code.
2. Open Terminal.
3. Install required packages:

```bash
pip install -r requirements.txt
```

4. Run the following command:

```bash
python -m weather_app.main
```

---

## Project Structure

```text
week6-weather-dashboard/

├── weather_app/
│   ├── __init__.py
│   ├── config.py
│   ├── weather_api.py
│   ├── weather_parser.py
│   ├── weather_display.py
│   └── main.py
│
├── data/
│   ├── favorites.json
│   └── cache/
│       └── weather_cache.json
│
├── tests/
│   ├── test_api.py
│   ├── test_parser.py
│   └── test_display.py
│
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

---

## Concepts Used

* API Integration
* HTTP Requests and Responses
* JSON Processing
* Environment Variables
* Data Caching
* Modular Programming
* File Handling
* Error Handling
* Functions
* Dictionaries and Lists

---

## Author

Aditi Dubey
