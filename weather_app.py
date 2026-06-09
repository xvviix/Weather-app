import tkinter as tk
from tkinter import messagebox
import urllib.request
import json
import datetime

# ─── CONFIG ───────────────────────────────────────────────────────────────────
API_KEY = "YOUR_API_KEY_HERE"   # <-- replace with your key from openweathermap.org
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

WEATHER_ICONS = {
    "Clear": "☀️",
    "Clouds": "☁️",
    "Rain": "🌧️",
    "Drizzle": "🌦️",
    "Thunderstorm": "⛈️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Fog": "🌫️",
    "Haze": "🌫️",
}

# ─── COLORS ───────────────────────────────────────────────────────────────────
BG_DARK   = "#1e1e2e"
BG_CARD   = "#2a2a3e"
ACCENT    = "#7c6ff0"
TEXT_MAIN = "#cdd6f4"
TEXT_SUB  = "#a6adc8"
TEXT_DIM  = "#6c7086"
SUCCESS   = "#a6e3a1"
WARN      = "#f9e2af"
DANGER    = "#f38ba8"

# ─── API ──────────────────────────────────────────────────────────────────────
def fetch_weather(city: str) -> dict:
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    try:
        with urllib.request.urlopen(url, timeout=8) as res:
            return json.loads(res.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise ValueError("City not found. Check the spelling.")
        elif e.code == 401:
            raise ValueError("Invalid API key. Check config.")
        else:
            raise ValueError(f"HTTP error {e.code}.")
    except urllib.error.URLError:
        raise ValueError("No internet connection.")

# ─── APP ──────────────────────────────────────────────────────────────────────
class WeatherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Weather App")
        self.geometry("440x580")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self._build_ui()

    # ── UI CONSTRUCTION ───────────────────────────────────────────────────────
    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=BG_DARK)
        header.pack(fill="x", padx=24, pady=(28, 0))

        tk.Label(header, text="Weather App", font=("Segoe UI", 20, "bold"),
                 bg=BG_DARK, fg=TEXT_MAIN).pack(anchor="w")
        tk.Label(header, text="Real-time weather from OpenWeatherMap",
                 font=("Segoe UI", 10), bg=BG_DARK, fg=TEXT_DIM).pack(anchor="w")

        # Search bar
        search_frame = tk.Frame(self, bg=BG_CARD, bd=0)
        search_frame.pack(fill="x", padx=24, pady=20)

        inner = tk.Frame(search_frame, bg=BG_CARD)
        inner.pack(fill="x", padx=14, pady=10)

        self.city_var = tk.StringVar()
        self.entry = tk.Entry(
            inner, textvariable=self.city_var,
            font=("Segoe UI", 13), bg=BG_CARD, fg=TEXT_MAIN,
            insertbackground=TEXT_MAIN, relief="flat", bd=0,
        )
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.insert(0, "Enter city name…")
        self.entry.bind("<FocusIn>",  self._clear_placeholder)
        self.entry.bind("<FocusOut>", self._restore_placeholder)
        self.entry.bind("<Return>",   lambda e: self._search())

        self.search_btn = tk.Button(
            inner, text="Search", font=("Segoe UI", 11, "bold"),
            bg=ACCENT, fg="#ffffff", activebackground="#6c5ce7",
            activeforeground="#ffffff", relief="flat", bd=0,
            padx=14, pady=4, cursor="hand2", command=self._search,
        )
        self.search_btn.pack(side="right")

        tk.Frame(search_frame, bg=TEXT_DIM, height=1).pack(fill="x", padx=14)

        # Result card (hidden until first search)
        self.card = tk.Frame(self, bg=BG_CARD, bd=0)
        self.card.pack(fill="x", padx=24)
        self.card.pack_forget()

        # Temperature + icon row
        top_row = tk.Frame(self.card, bg=BG_CARD)
        top_row.pack(fill="x", padx=20, pady=(20, 0))

        self.lbl_icon  = tk.Label(top_row, text="", font=("Segoe UI", 52),
                                   bg=BG_CARD, fg=TEXT_MAIN)
        self.lbl_icon.pack(side="left")

        temp_col = tk.Frame(top_row, bg=BG_CARD)
        temp_col.pack(side="left", padx=16)

        self.lbl_temp  = tk.Label(temp_col, text="", font=("Segoe UI", 44, "bold"),
                                   bg=BG_CARD, fg=TEXT_MAIN)
        self.lbl_temp.pack(anchor="w")

        self.lbl_desc  = tk.Label(temp_col, text="", font=("Segoe UI", 13),
                                   bg=BG_CARD, fg=TEXT_SUB)
        self.lbl_desc.pack(anchor="w")

        # City + country + time
        self.lbl_city  = tk.Label(self.card, text="", font=("Segoe UI", 16, "bold"),
                                   bg=BG_CARD, fg=TEXT_MAIN)
        self.lbl_city.pack(padx=20, anchor="w", pady=(8, 0))

        self.lbl_time  = tk.Label(self.card, text="", font=("Segoe UI", 10),
                                   bg=BG_CARD, fg=TEXT_DIM)
        self.lbl_time.pack(padx=20, anchor="w", pady=(0, 14))

        tk.Frame(self.card, bg=TEXT_DIM, height=1).pack(fill="x", padx=20)

        # Details grid
        grid = tk.Frame(self.card, bg=BG_CARD)
        grid.pack(fill="x", padx=20, pady=14)

        self.detail_labels = {}
        details = [
            ("feels_like", "Feels like"),
            ("humidity",   "Humidity"),
            ("wind",       "Wind speed"),
            ("pressure",   "Pressure"),
            ("visibility", "Visibility"),
            ("sunrise",    "Sunrise"),
        ]
        for i, (key, title) in enumerate(details):
            col = i % 3
            row = i // 3
            cell = tk.Frame(grid, bg=BG_CARD)
            cell.grid(row=row, column=col, padx=10, pady=8, sticky="w")
            tk.Label(cell, text=title, font=("Segoe UI", 9),
                     bg=BG_CARD, fg=TEXT_DIM).pack(anchor="w")
            val_lbl = tk.Label(cell, text="—", font=("Segoe UI", 12, "bold"),
                                bg=BG_CARD, fg=TEXT_MAIN)
            val_lbl.pack(anchor="w")
            self.detail_labels[key] = val_lbl

        # Status bar
        self.lbl_status = tk.Label(self, text="Type a city and press Search.",
                                    font=("Segoe UI", 9), bg=BG_DARK, fg=TEXT_DIM)
        self.lbl_status.pack(pady=(12, 0))

    # ── ACTIONS ───────────────────────────────────────────────────────────────
    def _clear_placeholder(self, _event=None):
        if self.city_var.get() == "Enter city name…":
            self.entry.delete(0, "end")
            self.entry.config(fg=TEXT_MAIN)

    def _restore_placeholder(self, _event=None):
        if not self.city_var.get():
            self.entry.insert(0, "Enter city name…")
            self.entry.config(fg=TEXT_DIM)

    def _search(self):
        city = self.city_var.get().strip()
        if not city or city == "Enter city name…":
            self._set_status("Please enter a city name.", color=WARN)
            return

        self._set_status("Fetching weather data…", color=TEXT_DIM)
        self.search_btn.config(state="disabled")
        self.after(50, lambda: self._do_fetch(city))

    def _do_fetch(self, city: str):
        try:
            data = fetch_weather(city)
            self._update_ui(data)
            self._set_status(f"Updated at {datetime.datetime.now().strftime('%H:%M:%S')}", color=SUCCESS)
        except ValueError as e:
            self._set_status(str(e), color=DANGER)
            self.card.pack_forget()
        finally:
            self.search_btn.config(state="normal")

    def _update_ui(self, data: dict):
        main    = data["main"]
        weather = data["weather"][0]
        wind    = data["wind"]
        sys_    = data["sys"]
        tz_off  = data.get("timezone", 0)

        condition = weather["main"]
        icon      = WEATHER_ICONS.get(condition, "🌡️")
        desc      = weather["description"].capitalize()
        temp      = round(main["temp"])
        feels     = round(main["feels_like"])
        humidity  = main["humidity"]
        pressure  = main["pressure"]
        vis_m     = data.get("visibility", 0)
        vis_km    = round(vis_m / 1000, 1)
        wind_spd  = round(wind.get("speed", 0) * 3.6, 1)

        # Sunrise local time
        sunrise_utc = datetime.datetime.utcfromtimestamp(sys_["sunrise"])
        sunrise_loc = sunrise_utc + datetime.timedelta(seconds=tz_off)

        city_name = data["name"]
        country   = sys_.get("country", "")
        local_now = datetime.datetime.utcnow() + datetime.timedelta(seconds=tz_off)

        # Update widgets
        self.lbl_icon.config(text=icon)
        self.lbl_temp.config(text=f"{temp}°C")
        self.lbl_desc.config(text=desc)
        self.lbl_city.config(text=f"{city_name}, {country}")
        self.lbl_time.config(text=f"Local time: {local_now.strftime('%A, %d %b %Y  %H:%M')}")

        self.detail_labels["feels_like"].config(text=f"{feels}°C")
        self.detail_labels["humidity"].config(text=f"{humidity}%")
        self.detail_labels["wind"].config(text=f"{wind_spd} km/h")
        self.detail_labels["pressure"].config(text=f"{pressure} hPa")
        self.detail_labels["visibility"].config(text=f"{vis_km} km")
        self.detail_labels["sunrise"].config(text=sunrise_loc.strftime("%H:%M"))

        self.card.pack(fill="x", padx=24)

    def _set_status(self, msg: str, color: str = TEXT_DIM):
        self.lbl_status.config(text=msg, fg=color)


# ─── ENTRY POINT ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
