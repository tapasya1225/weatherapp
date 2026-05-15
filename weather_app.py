import requests

api_key = "bb775fb894214fc2b4e42549261505"

city = input("Enter city name: ")

url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

response = requests.get(url)

data = response.json()

if "error" not in data:

    city_name = data["location"]["name"]
    country = data["location"]["country"]
    temperature = data["current"]["temp_c"]
    humidity = data["current"]["humidity"]
    condition = data["current"]["condition"]["text"]
    wind_speed = data["current"]["wind_kph"]

    print("\n====== Weather Report ======")
    print(f"City: {city_name}")
    print(f"Country: {country}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")
    print(f"Wind Speed: {wind_speed} kph")

else:
    print("❌ Error:", data["error"]["message"])