from flask import Flask, render_template, request
from utils import get_weather

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form["city"]
        data = get_weather(city)

        if "error" in data:
            error = data["error"]
        else:
            weather = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "condition": data["weather"][0]["description"].title(),
                "wind": data["wind"]["speed"]
            }

    return render_template("index.html", weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True)