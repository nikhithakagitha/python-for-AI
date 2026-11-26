
import requests
import pandas as pd

# Guntur coordinates
latitude = 16.3067
longitude = 80.4365

# API URL
url = "https://api.open-meteo.com/v1/forecast"

# Parameters
params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": [
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_sum",
        "weather_code"
    ],
    "forecast_days": 7,
    "timezone": "auto"
}

# Fetch weather data
response = requests.get(url, params=params, timeout=20)

# Check response
response.raise_for_status()

# Convert JSON response into Python dictionary
data = response.json()

# Extract daily data
daily = data["daily"]

# Create Pandas DataFrame
df = pd.DataFrame({
    "Date": daily["time"],
    "Max_Temperature": daily["temperature_2m_max"],
    "Min_Temperature": daily["temperature_2m_min"],
    "Rainfall": daily["precipitation_sum"],
    "Weather_Code": daily["weather_code"]
})

# Save as CSV in the current working directory
df.to_csv("7_days_weather.csv", index=False)

# Display the result
print(df)

print("\nCSV file saved successfully!")
