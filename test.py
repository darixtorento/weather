import requests

API_KEY = 'f0e246e1409772d95114fcc3480f0b27'

def get_coordinates(location):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={location}&limit=1&appid={API_KEY}"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Geocoding API error: {response.status_code}")

    data = response.json()
    print(data)
    # Take the first result
    return data[0]['lat'], data[0]['lon']

def get_weather_by_coords(lat, lon):
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Weather API error: {response.status_code}")
    data = response.json()
    return data

def get_capital_city(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    response = requests.get(url)
    data = response.json()

def main():
    location = input("Enter a country or location name: ")
    try:
        lat, lon = get_coordinates(location)
        weather = get_weather_by_coords(lat, lon)
        temp = weather['main']['temp']
        description = weather['weather'][0]['description']
        print(f"Weather in {location}: {temp}°C, {description}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()
