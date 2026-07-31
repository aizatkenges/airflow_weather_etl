import requests
api_key = 'd383f24fe21d87d27ccc24e52987bee0' 
api_url = 'http://api.weatherstack.com/current?access_key={api_key}&query=New York'

'''
def fetch_data():
    print('Fetching weather data from WeatherStack API ...')
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print('API response received succesfully')
    except requests.exception.RequestException as e:
        print(f'An error occured: {e}')
        raise


fetch_data()

'''
def mock_fetch_data():
    return {
        "request": {
            "type": "City",
            "query": "Almaty, Kazakhstan",
            "language": "en",
            "unit": "m"
        },
        "location": {
            "name": "Almaty",
            "country": "Kazakhstan",
            "region": "Almaty",
            "lat": "43.2389",
            "lon": "76.8897",
            "timezone_id": "Asia/Almaty",
            "localtime": "2026-06-27 12:45:00",
            "localtime_epoch": 1782554700,
            "utc_offset": "+6.0"
        },
        "current": {
            "observation_time": "06:45 AM",
            "temperature": 29,
            "weather_code": 113,
            "weather_icons": [
                "https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png"
            ],
            "weather_description": [
                "Sunny"
            ],
            "astro": {
                "sunrise": "05:13 AM",
                "sunset": "08:35 PM",
                "moonrise": "03:21 AM",
                "moonset": "06:12 PM",
                "moon_phase": "Waxing Crescent",
                "moon_illumination": 18
            },
            "air_quality": {
                "co": "235.4",
                "no2": "8.1",
                "o3": "61.3",
                "so2": "3.4",
                "pm2_5": "12.8",
                "pm10": "20.5",
                "us-epa-index": 2,
                "gb-defra-index": 2
            },
            "wind_speed": 14,
            "wind_degree": 210,
            "wind_dir": "SSW",
            "pressure": 1012,
            "precip": 0,
            "humidity": 37,
            "cloudcover": 5,
            "feelslike": 31,
            "uv_index": 8,
            "visibility": 10
        }
    }