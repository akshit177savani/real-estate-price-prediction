from flask import Flask, request, jsonify
import util

app = Flask(__name__)

util.load_saved_artifacts()


@app.route("/")
def health():
    return "OK"


@app.route("/get_location_name")
def get_location_name():
    response = jsonify({
        "locations": util.get_location_name()
    })
    response.headers.add("Access-Control-Allow-Origin", "*")
    return response


@app.route("/predict_price", methods=["POST"])
def predict_home_price():
    try:
        total_sqft = float(request.form["total_sqft"])
        location = request.form["location"]
        bhk = int(request.form["bhk"])
        bath = int(request.form["bath"])
    except Exception as e:
        return jsonify({"error": f"Invalid input: {e}"}), 400

    estimated = util.get_estimated_price(total_sqft, location, bhk, bath)

    response = jsonify({
        "estimated_price": estimated
    })
    response.headers.add("Access-Control-Allow-Origin", "*")
    return response


if __name__ == "__main__":
    print("Starting Python flask server for home price prediction...")
    app.run(debug=True, host="127.0.0.1", port=8000)
