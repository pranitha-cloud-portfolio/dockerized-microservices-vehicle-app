
from flask import Flask, jsonify

app = Flask(__name__)

cars = [
    {
        "id": 1,
        "name": "BMW",
        "model": "BMW 3 Series",
        "type": "Luxury Sedan"
    },
    {
        "id": 2,
        "name": "Audi",
        "model": "Audi A6",
        "type": "Luxury Sedan"
    },
    {
        "id": 3,
        "name": "Mercedes",
        "model": "C-Class",
        "type": "Luxury Sedan"
    }
]

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Cars API",
        "total_cars": len(cars)
    })

@app.route("/cars")
def get_cars():
    return jsonify(cars)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
