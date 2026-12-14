
from flask import Flask, jsonify

app = Flask(__name__)

bikes = [
    {
        "id": 1,
        "name": "Royal Enfield",
        "model": "Classic 350",
        "type": "Cruiser"
    },
    {
        "id": 2,
        "name": "Yamaha",
        "model": "R15",
        "type": "Sports Bike"
    }
]

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Bikes API",
        "total_bikes": len(bikes)
    })

@app.route("/bikes")
def get_bikes():
    return jsonify(bikes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
