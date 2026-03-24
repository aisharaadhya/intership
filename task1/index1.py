import requests
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import pandas as pd

# ============================================
# CONFIGURATION
# ============================================
API_KEY = "fd3dd7e5f2a881dc3d8de5e092d5bd3d"
CITIES = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata"]

# ============================================
# STEP 1: FETCH DATA FROM API
# ============================================
def fetch_weather(city):
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(url, params=params)
    data = response.json()
    return {
        "City": city,
        "Temperature (°C)": data["main"]["temp"],
        "Feels Like (°C)": data["main"]["feels_like"],
        "Humidity (%)": data["main"]["humidity"],
        "Wind Speed (m/s)": data["wind"]["speed"],
        "Condition": data["weather"][0]["description"].title()
    }

print("Fetching weather data...")
weather_data = [fetch_weather(city) for city in CITIES]
df = pd.DataFrame(weather_data)
print(df)

# ============================================
# STEP 2: CREATE VISUALIZATION DASHBOARD
# ============================================
sns.set_theme(style="darkgrid")
fig = plt.figure(figsize=(16, 10))
fig.suptitle("India Weather Dashboard", fontsize=20, fontweight="bold")
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.35)

# --- Chart 1: Temperature Bar Chart ---
ax1 = fig.add_subplot(gs[0, 0])
colors = sns.color_palette("coolwarm", len(CITIES))
bars = ax1.bar(df["City"], df["Temperature (°C)"], color=colors, edgecolor="white")
ax1.set_title("Temperature by City", fontsize=13, fontweight="bold")
ax1.set_ylabel("Temperature (°C)")
ax1.set_xlabel("City")
for bar, val in zip(bars, df["Temperature (°C)"]):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
             f"{val:.1f}C", ha="center", fontsize=9)

# --- Chart 2: Humidity Bar Chart ---
ax2 = fig.add_subplot(gs[0, 1])
sns.barplot(data=df, x="City", y="Humidity (%)", palette="Blues_d", ax=ax2)
ax2.set_title("Humidity by City", fontsize=13, fontweight="bold")
ax2.set_ylabel("Humidity (%)")
ax2.set_xlabel("City")

# --- Chart 3: Temperature vs Feels Like ---
ax3 = fig.add_subplot(gs[1, 0])
ax3.plot(CITIES, df["Temperature (°C)"], marker="o", label="Actual Temp", color="tomato", linewidth=2)
ax3.plot(CITIES, df["Feels Like (°C)"], marker="s", label="Feels Like", color="steelblue", linewidth=2, linestyle="--")
ax3.set_title("Actual vs Feels Like Temperature", fontsize=13, fontweight="bold")
ax3.set_ylabel("Temperature (°C)")
ax3.legend()

# --- Chart 4: Wind Speed ---
ax4 = fig.add_subplot(gs[1, 1])
sns.barplot(data=df, x="City", y="Wind Speed (m/s)", palette="Greens_d", ax=ax4)
ax4.set_title("Wind Speed by City", fontsize=13, fontweight="bold")
ax4.set_ylabel("Wind Speed (m/s)")
ax4.set_xlabel("City")

plt.tight_layout()
plt.savefig("weather_dashboard.png", dpi=150, bbox_inches="tight")
print("\nDone! Dashboard saved as 'weather_dashboard.png'")
plt.show()