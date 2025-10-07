import json
from flask import Flask, render_template, request
import requests
app = Flask(__name__)            # this for creating app instance

def get_coordinates(location):
    """
    This function receives a city otr a country and returns the coordinates of the location.
    It uses open-metro API

    :return:
    latitude and longitude of the given location
    """
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}&count=1"
    response = requests.get(url)
    if response.status_code != 200:
        return None

    data = response.json()                     #we get the response and we need JSON
    if not data.get("results"):
        return None

    result = data["results"][0]                # example: https://geocoding-api.open-meteo.com/v1/search?name=berlin&count=1
    return result["latitude"], result["longitude"], result["country"]

def get_weather_data(lat, lon):
    """
    this function receives the latitude and longitude of a given location.
    It receives these parameters from get_coordinates function.
    :return:
    this function returns the forcast of a given location
    """
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&daily=temperature_2m_max,temperature_2m_min,relative_humidity_2m_mean"
        f"&timezone=auto"
    )
    response = requests.get(url)
    data = response.json()
    if "daily" not in data:
        return None

    #screenshot is attached in the project folder for explanation of how daily_data looks. The API return
    # The API returns Dictionary of List. each key in the dictionary contains a list. the list is the variables of the weather
    # this also explaining the loop

    daily_data = data["daily"]
    forecast = []

    for i in range(len(daily_data["time"])):
        #this loops builds LIST of dictionary. We created a list, called forecast.
        #each element in the LIST, should be  a dictionary that contains : key is the header , value is the actual value
        #This structure is required for loop in HTML
        #the for loop runs on the elements of "time", which is the first list in the dictionary

        forecast.append({
            "date": daily_data["time"][i],
            "temp_max": daily_data["temperature_2m_max"][i],
            "temp_min": daily_data["temperature_2m_min"][i],
            "humidity": daily_data["relative_humidity_2m_mean"][i]
        })

    return forecast

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = request.form["location"].strip()
    coords = get_coordinates(city)
    if not coords:
        return f"Could not find location: {city}", 404
    lat, lon, country = coords
    weather = get_weather_data(lat, lon)
    if not weather:
        return "Could not get weather data", 500
    return render_template("weather.html", city=city, country=country, weather=weather)

if __name__ == "__main__":
    app.run(debug=True)