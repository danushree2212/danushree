import requests
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Fetch Weather Data
# ----------------------------
def get_weather_forecast(city, api_key, units="metric"):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units={units}"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API request failed: {response.status_code} - {response.text}")
    return response.json()

# ----------------------------
# Process Weather Data
# ----------------------------
def process_weather_data(data):
    forecasts = data["list"]
    records = []

    for entry in forecasts:
        dt = entry["dt_txt"]
        temp = entry["main"]["temp"]
        humidity = entry["main"]["humidity"]
        wind_speed = entry["wind"]["speed"]
        weather = entry["weather"][0]["description"]

        records.append([dt, temp, humidity, wind_speed, weather])

    df = pd.DataFrame(records, columns=["DateTime", "Temperature", "Humidity", "WindSpeed", "Description"])
    df["DateTime"] = pd.to_datetime(df["DateTime"])
    return df

# ----------------------------
# Visualization
# ----------------------------
def plot_weather(df, city):
    df.set_index("DateTime", inplace=True)

    plt.figure(figsize=(14, 8))

    # Temperature
    plt.subplot(3, 1, 1)
    plt.plot(df.index, df["Temperature"], color='red', label='Temperature (°C)')
    plt.title(f"Weather Forecast for {city}")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.legend()

    # Humidity
    plt.subplot(3, 1, 2)
    plt.plot(df.index, df["Humidity"], color='blue', label='Humidity (%)')
    plt.ylabel("Humidity (%)")
    plt.grid(True)
    plt.legend()

    # Wind Speed
    plt.subplot(3, 1, 3)
    plt.plot(df.index, df["WindSpeed"], color='green', label='Wind Speed (m/s)')
    plt.ylabel("Wind Speed (m/s)")
    plt.xlabel("DateTime")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.show()

# ----------------------------
# Main Program
# ----------------------------
def main():
    print("=== Weather Data Analysis & Visualization ===")
    city = input("🏙️ Enter the city name: ").strip()
    api_key="e5e4bd4f282af142d25a42ae11accc3e"
    units = "metric"  # Use "imperial" for Fahrenheit/mph

    try:
        print(f"\nFetching weather data for '{city}'...\n")
        raw_data = get_weather_forecast(city, api_key, units)
        df_weather = process_weather_data(raw_data)

        print("✅ Data successfully fetched and processed!\n")
        print("📊 Sample Data:")
        print(df_weather.head())

        plot_weather(df_weather, city)

    except Exception as e:
        print("\n❌ Error:", e)

# ----------------------------
# Run the Program
# ----------------------------
if __name__ == "__main__":
    main()
    
