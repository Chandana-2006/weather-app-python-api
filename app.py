from flask import Flask, render_template, request
from utils import get_weather
from datetime import datetime

app = Flask(__name__)


@app.template_filter("datetime")
def format_datetime(timestamp):
    return datetime.fromtimestamp(timestamp).strftime("%I:%M %p")


@app.route("/", methods=["GET", "POST"])
def home():

    weather = None
    error = None

    if request.method == "POST":

        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name."

        else:

            data = get_weather(city)

            if "error" in data:
                error = data["error"]

            else:
                weather = data

    return render_template(
        "index.html",
        weather=weather,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)