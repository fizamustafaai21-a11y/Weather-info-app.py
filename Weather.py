import requests
import tkinter as tk
from tkinter import messagebox

# ---------------- API Setup ----------------
API_KEY = "YOUR_API_KEY"  # <-- Apni OpenWeatherMap API key dalen
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# ---------------- Functions ----------------
def get_weather():
    city = city_entry.get().strip()
    country = country_entry.get().strip().upper()  # Optional country code

    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    # City + optional country code
    query = f"{city},{country}" if country else city

    params = {
        "q": query,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data.get("cod") != 200:
            messagebox.showerror("Error", f"City not found: {city}")
            return

        # Extract info
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        # Display in labels
        temp_label.config(text=f"Temperature: {temp}°C")
        humidity_label.config(text=f"Humidity: {humidity}%")
        condition_label.config(text=f"Condition: {condition.title()}")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("🌤 Weather Info App")
root.geometry("400x300")
root.resizable(False, False)

# City input
tk.Label(root, text="Enter City:", font=("Arial", 12)).pack(pady=(20,5))
city_entry = tk.Entry(root, width=25, font=("Arial", 14))
city_entry.pack()
city_entry.focus()

# Optional Country input
tk.Label(root, text="Enter Country Code (Optional, e.g., PK for Pakistan):", font=("Arial", 10)).pack(pady=(10,5))
country_entry = tk.Entry(root, width=10, font=("Arial", 12))
country_entry.pack()

# Get Weather button
get_button = tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 12))
get_button.pack(pady=15)

# Labels to display weather
temp_label = tk.Label(root, text="", font=("Arial", 12))
temp_label.pack(pady=5)

humidity_label = tk.Label(root, text="", font=("Arial", 12))
humidity_label.pack(pady=5)

condition_label = tk.Label(root, text="", font=("Arial", 12))
condition_label.pack(pady=5)

# Run GUI loop
root.mainloop()