import requests, os

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def fetch_weather(cidade):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": cidade,
        "appid": API_KEY,
        "units": "metric",
        "lang": "pt_br"
    }
    r = requests.get(url, params=params)
    r.raise_for_status()
    return r.json()
