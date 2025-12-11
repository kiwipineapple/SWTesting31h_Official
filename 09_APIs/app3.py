import requests 
from pprint import pprint

API_KEY = "a40d32d92994f36fbf31e815dc7b86b7"
CITY = "Berlin"
LANG = "de"

BASE_URL = f"https://api.openweathermap.org/data/2.5/weather"


params = {
    "q": CITY,
    "appid": API_KEY,
    "units": "metric"

}



response = requests.get(BASE_URL, params=params)

data = response.json()

pprint(data)

# Name
print(data["name"])

# Temperature
print(data["main"]["temp"])


# Description
print(data["weather"][0]["description"])