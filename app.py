from flask import Flask, render_template, request, jsonify
from scraper import get_weather

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/weather')
def weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "Please provide a city"}), 400
    data = get_weather(city)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
