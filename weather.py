import requests


# ==========================================================
# WEATHER
# ==========================================================

def get_weather(city="Ahilyanagar"):

    locations = {
        "ahilyanagar": (19.0948, 74.7480),
        "ahmednagar": (19.0948, 74.7480),
        "pune": (18.5204, 73.8567),
        "mumbai": (19.0760, 72.8777),
        "nashik": (19.9975, 73.7898),
        "aurangabad": (19.8762, 75.3433),
        "chhatrapati sambhajinagar": (19.8762, 75.3433),
        "delhi": (28.6139, 77.2090),
        "bangalore": (12.9716, 77.5946),
        "hyderabad": (17.3850, 78.4867),
    }

    city_key = city.lower().strip()

    # If city isn't available, use Ahilyanagar
    if city_key not in locations:
        city_key = "ahilyanagar"

    latitude, longitude = locations[city_key]

    try:

        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "timezone": "auto"
        }

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        current = data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        feels_like = current["apparent_temperature"]
        weather_code = current["weather_code"]
        wind = current["wind_speed_10m"]

        # Weather descriptions
        descriptions = {

            0: "clear sky",

            1: "mainly clear",

            2: "partly cloudy",

            3: "overcast",

            45: "foggy",
            48: "foggy",

            51: "light drizzle",
            53: "moderate drizzle",
            55: "heavy drizzle",

            61: "light rain",
            63: "moderate rain",
            65: "heavy rain",

            71: "light snow",
            73: "moderate snow",
            75: "heavy snow",

            80: "light rain showers",
            81: "moderate rain showers",
            82: "heavy rain showers",

            95: "thunderstorm",
            96: "thunderstorm with hail",
            99: "thunderstorm with heavy hail"
        }

        condition = descriptions.get(
            weather_code,
            "unknown conditions"
        )

        city_display = city_key.title()

        result = (
            f"Current weather in {city_display}: "
            f"{temperature} degrees Celsius, "
            f"{condition}. "
            f"It feels like {feels_like} degrees. "
            f"Humidity is {humidity} percent. "
            f"Wind speed is {wind} kilometers per hour."
        )

        return result

    except requests.exceptions.RequestException as error:

        print("Weather API error:", error)

        return "I cannot connect to the weather service right now."

    except Exception as error:

        print("Weather error:", error)

        return "I could not retrieve the weather information."


# ==========================================================
# WEATHER COMMAND
# ==========================================================

def get_weather_for_command(command):

    command = command.lower().strip()

    cities = [
        "ahilyanagar",
        "ahmednagar",
        "pune",
        "mumbai",
        "nashik",
        "aurangabad",
        "chhatrapati sambhajinagar",
        "delhi",
        "bangalore",
        "hyderabad"
    ]

    # Check whether a city was mentioned
    for city in cities:

        if city in command:

            return get_weather(city)

    # No city mentioned
    # Use default location
    return get_weather("Ahilyanagar")