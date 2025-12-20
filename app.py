from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# ---------- Language Text ----------
TEXT = {
    "en": {
        "title": "AI Based Crops Advisory System",
        "soil": "Soil Type",
        "season": "Season",
        "button": "Get Advisory",
        "crop": "Recommended Crops",
        "fert": "Fertilizer Advice",
        "weather": "Current Weather",
        "market": "Market Prices"
    },
    "hi": {
        "title": "स्मार्ट फसल सलाह प्रणाली",
        "soil": "मिट्टी का प्रकार",
        "season": "मौसम",
        "button": "सलाह प्राप्त करें",
        "crop": "अनुशंसित फसलें",
        "fert": "उर्वरक सलाह",
        "weather": "मौसम जानकारी",
        "market": "बाजार मूल्य"
    }
}

# ---------- Advisory Logic ----------
def recommend_crop(soil, season):
    if soil == "loamy" and season == "kharif":
        return "Rice, Maize"
    elif soil == "black" and season == "rabi":
        return "Wheat, Chickpea"
    elif soil == "sandy":
        return "Groundnut, Millet"
    else:
        return "Vegetables"

def fertilizer_advice(crop):
    return {
        "Rice": "Urea + DAP",
        "Wheat": "Urea + Potash",
        "Maize": "NPK 10:26:26",
        "Groundnut": "Gypsum + SSP"
    }.get(crop, "Balanced NPK")

# ---------- Weather API ----------
def get_weather(city="Delhi"):
    API_KEY = "7b525d0986858ad335210c80"  # Replace this with your OpenWeather API Key
    #city="Bengluru"
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        data = requests.get(url).json()
        # Extracting weather and temperature
        weather_description = data['weather'][0]['description']
        temperature = data['main']['temp']
        return f"{weather_description}, {temperature}°C"
    except Exception as e:
        print(f"Error: {e}")  # Print the error if the API request fails
        return "Weather data unavailable"

@app.route("/", methods=["GET", "POST"])
def index():
    lang = request.args.get("lang", "en")
    text = TEXT[lang]

    recommendation = fertilizer = weather = None
    city = "Delhi"  # Default city
    if request.method == "POST":
        soil = request.form["soil"]
        season = request.form["season"]
        city = request.form["city"]  # Capture city input from form
        recommendation = recommend_crop(soil, season)
        fertilizer = fertilizer_advice(recommendation.split(",")[0])
        weather = get_weather(city)

    return render_template(
        "index.html",
        text=text,
        recommendation=recommendation,
        fertilizer=fertilizer,
        weather=weather,
        lang=lang,
        city=city
    )

@app.route("/market")
def market():
    prices = {
        "Rice": "₹2200 / quintal",
        "Wheat": "₹2400 / quintal",
        "Maize": "₹1800 / quintal"
    }
    return render_template("market.html", prices=prices)

if __name__ == "__main__":
    app.run(debug=True)
