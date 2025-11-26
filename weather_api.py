import  requests
from httplib2.auth import params

API_KEY = "bfb9b7aa02a1c7c1d3e02bf9e07772d5"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data.get("cod") != 200:
          print("City not found. Please try again.")
          return

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        print(f"\nTemperature: {temperature}°C")
        print(f"Description: {description}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} m/s")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def main():
    print("==== WEATHER APP ====")
    city = input("Enter city name: ")
    get_weather(city)

if __name__ == "__main__":
    main()
