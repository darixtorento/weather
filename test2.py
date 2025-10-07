import requests

API_KEY = 'f0e246e1409772d95114fcc3480f0b27'

def is_country(name):
    try:
        url = f"https://restcountries.com/v3.1/name/{name}"
        response = requests.get(url)
        if response.status_code != 200:
            return False
        data = response.json()
        if data and "capital" in data[0]:
            return True
        return False
    except:
        return False

def get_capital_city(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    if not data or "capital" not in data[0]:
        raise Exception(f"No capital found for '{country_name}'")
    return data[0]["capital"][0]

def get_coordinates(location):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={location}&limit=1&appid={API_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Geocoding API error: {response.status_code}")
    data = response.json()
    if not data:
        return None
    return data[0]['lat'], data[0]['lon'], data[0]['name']

def get_weather_by_coords(lat, lon):
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Weather API error: {response.status_code}")
    return response.json()

def main():
    location = input("Enter a city or country name: ").strip()

    try:
        if is_country(location):
            print(f"Detected country '{location}'. Looking up its capital...")
            location_to_use = get_capital_city(location)
            print(f"Using capital city: {location_to_use}")
        else:
            location_to_use = location

        coords = get_coordinates(location_to_use)
        if coords is None:
            raise Exception(f"Location '{location_to_use}' not found by geocoding API")

        lat, lon, resolved_name = coords
        weather = get_weather_by_coords(lat, lon)

        temp = weather['main']['temp']
        description = weather['weather'][0]['description']

        print(f"Weather in {resolved_name}: {temp}°C, {description}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
