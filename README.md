# Weather App

## Project Overview
A Python-based weather application that fetches current weather conditions and a 5-day forecast for a city using the OpenWeather API.

## Features
- Get current temperature and feels-like temperature.
- View humidity, weather conditions, and wind speed.
- Get a 5-day weather forecast.
- Search weather by city name.
- Simple interactive command-line interface.

## Technologies Used
- Python
- Requests
- OpenWeather API
- JSON

## Installation
Install the required library:

```bash
pip install -r requirements.txt
```

## API Key Setup
This project requires an OpenWeather API key.

Set your API key in PowerShell before running the app:

```powershell
$env:OPENWEATHER_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own API key. Do not share or upload your API key.

## How to Run
Run the application:

```bash
python weather_app.py
```

Choose an option from the menu:
1. Current Weather
2. 5-Day Forecast
3. Exit

Enter a city name when prompted.

## Project Structure
```text
Weather_App/
├── weather_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Learning Outcomes
- Making API requests using Python.
- Parsing JSON responses.
- Handling API and connection errors.
- Working with environment variables.
- Building a command-line application.

## Author
Dharshini Nanthakumar