import requests
import random

API_KEY = "7092f625093ae8c880baa6c08aecba3a" ``

def get_weather(city):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
        res = requests.get(url).json()
        w = res["weather"][0]["main"]

        if w in ["Rain","Thunderstorm"]:
            return "Bad"
        return "Clear"
    except:
        return "Unknown"


def get_traffic():
    return random.choice(["Low","Medium","High"])


def enrich_data(df):
    df["Weather"] = df["Destination"].apply(get_weather)
    df["Traffic"] = [get_traffic() for _ in range(len(df))]
    return df