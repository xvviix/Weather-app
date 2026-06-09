# 🌤️ Weather App

A clean, real-time desktop weather application built with Python and Tkinter, using the OpenWeatherMap API to fetch live weather data for any city in the world.

> **Day 2** of my portfolio challenge — building one Python project per day to develop real-world skills.

---

## ✨ Features

- 🔍 **Live weather data** for any city via OpenWeatherMap API
- 🌡️ Temperature, feels-like, humidity, pressure, visibility
- 🌅 Local sunrise time adjusted for each city's timezone
- 💨 Wind speed in km/h
- 🎨 Dark-themed GUI built entirely with standard `tkinter` (no extra UI libraries needed)
- ⚡ Async-style fetch — UI stays responsive while loading
- 🛡️ Full error handling: invalid city, no internet, bad API key

---

## 📸 Preview

```
┌──────────────────────────────────────────┐
│  Weather App                             │
│  Real-time weather from OpenWeatherMap   │
│                                          │
│  [ Enter city name…        ] [ Search ]  │
│                                          │
│     ☀️  24°C                            | 
│      Clear sky                           │
│  Tehran, IR                              │
│  Local time: Tuesday, 09 Jun 2026  14:32 │
│  ──────────────────────────────────────  │
│  Feels like  Humidity   Wind speed       │
│  22°C        38%        12.6 km/h        │
│                                          │
│  Pressure    Visibility  Sunrise         │
│  1012 hPa    10.0 km     05:14           │
└──────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/xvviix/weather_app.git
cd weather_app
```

### 2. Get a free API key
1. Sign up at [openweathermap.org](https://openweathermap.org/api)
2. Go to **API Keys** in your account
3. Copy your key (it activates within ~10 minutes)

### 3. Add your API key
Open `weather_app.py` and replace line 8:
```python
API_KEY = "YOUR_API_KEY_HERE"
```
with your actual key.

### 4. Run the app
```bash
python weather_app.py
```

> **Requirements:** Python 3.7+ — no third-party packages needed!

---

## 🧠 Concepts Practiced

| Concept | Where used |
|---|---|
| REST API + HTTP requests | `urllib.request` to call OpenWeatherMap |
| JSON parsing | Extracting temperature, wind, etc. |
| GUI programming | `tkinter` widgets, layout, event binding |
| Error handling | `try/except` for network & API errors |
| `datetime` & timezones | Converting UTC timestamps to local time |
| OOP (classes) | `WeatherApp` extends `tk.Tk` |

---

## 📁 Project Structure

```
weather_app/
├── weather_app.py   # Main application (single file)
└── README.md
```

---

## 🔮 Planned Improvements

- [ ] 5-day forecast panel
- [ ] Search history / favorites
- [ ] Auto-detect location via IP
- [ ] Unit toggle (°C / °F)
- [ ] Weather condition backgrounds

---

## 📜 License

MIT — free to use and modify.
