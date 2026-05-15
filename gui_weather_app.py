import tkinter as tk
import requests

# =========================
# WEATHER API KEY
# =========================
api_key = "17b9c437b5f844469c543807261505"


# =========================
# FUNCTION TO GET WEATHER
# =========================
def get_weather():

    city = city_entry.get()

    # WeatherAPI URL
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

    # Request data
    response = requests.get(url)

    # Convert to JSON
    data = response.json()

    # Check for errors
    if "error" not in data:

        city_name = data["location"]["name"]
        country = data["location"]["country"]

        temperature = data["current"]["temp_c"]
        humidity = data["current"]["humidity"]

        condition = data["current"]["condition"]["text"]

        wind_speed = data["current"]["wind_kph"]

        result = f"""
📍 City: {city_name}
🌍 Country: {country}

🌡 Temperature: {temperature}°C
💧 Humidity: {humidity}%

☁ Condition: {condition}
🌬 Wind Speed: {wind_speed} kph
"""

        result_label.config(text=result)

    else:
        result_label.config(text="❌ Invalid city name")


# =========================
# MAIN WINDOW
# =========================
root = tk.Tk()

root.title("Weather App")

root.geometry("500x500")

root.configure(bg="#1e1e1e")


# =========================
# HEADING
# =========================
heading = tk.Label(
    root,
    text="Weather App",
    font=("Arial", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

heading.pack(pady=20)


# =========================
# INPUT BOX
# =========================
city_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=25
)

city_entry.pack(pady=20)


# =========================
# SEARCH BUTTON
# =========================
search_button = tk.Button(
    root,
    text="Search",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=get_weather
)

search_button.pack(pady=10)


# =========================
# RESULT LABEL
# =========================
result_label = tk.Label(
    root,
    text="Weather information will appear here",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white",
    justify="left"
)

result_label.pack(pady=20)


# =========================
# RUN APP
# =========================
root.mainloop()