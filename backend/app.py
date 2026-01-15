from flask import Flask, render_template, jsonify
from services.inventory_service import get_current_inventory
from services.forecast_service import forecast_next_30_days
from services.alert_service import check_alert
from services.transfer_service import suggest_transfer

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/inventory")
def inventory():
    return jsonify(get_current_inventory())

@app.route("/api/forecast")
def forecast():
    return jsonify(forecast_next_30_days())

@app.route("/api/alert")
def alert():
    return jsonify(check_alert())

@app.route("/api/transfer")
def transfer():
    return jsonify(suggest_transfer())

if __name__ == "__main__":
    app.run(debug=True)
