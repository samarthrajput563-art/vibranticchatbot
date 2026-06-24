import requests



API_KEY = "217bca67855077e6b2c508d3f8814447"

def get_weather():

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q=Delhi"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    data = requests.get(url).json()

    return {
        "temp": data["main"]["temp"],
        "city": data["name"],
        "condition": data["weather"][0]["main"]
    }

