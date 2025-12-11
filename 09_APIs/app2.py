import requests 
from pprint import pprint


# https://api.openweathermap.org/data/2.5/weather?q=Berlin&appid=a40d32d92994f36fbf31e815dc7b86b7&units=metric&lang=de

API_KEY = "a40d32d92994f36fbf31e815dc7b86b7"
CITY = "Berlin"
LANG = "de"

URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric&lang={LANG}"


def get_weather():
    response = requests.get(URL)
    data = response.json()

    print("Response Code:", response.status_code)


    if response.status_code != 200:
        raise RuntimeError(data.get("message", "Failed to fetch weather infos"))

    return data



def main():
    data = get_weather()

    city = data["name"]

    # Temperature
    temp = data["main"]["temp"]


    # Description
    desc = data["weather"][0]["description"]

    print(f"City: {city} - Temp: {temp} - Desc: {desc}")



if __name__ == "__main__":
    main()