
from flask import Flask, render_template
import requests

app = Flask(__name__)

CARS_API = "https://vehicle-cars-api.internal.icydesert-07b9d22f.centralindia.azurecontainerapps.io"
BIKES_API = "https://vehicle-bikes-api.internal.icydesert-07b9d22f.centralindia.azurecontainerapps.io"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/cars")
def cars():
    response = requests.get(f"{CARS_API}/cars")
    vehicles = response.json()
    return render_template(
        "vehicles.html",
        vehicles=vehicles,
        title="Car Collection"
    )

@app.route("/bikes")
def bikes():
    response = requests.get(f"{BIKES_API}/bikes")
    vehicles = response.json()
    return render_template(
        "vehicles.html",
        vehicles=vehicles,
        title="Bike Collection"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
