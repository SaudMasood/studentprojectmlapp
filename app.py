from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("study_model.pkl", "rb"))

@app.route("/")
def home():
    return "API is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    hours = float(data["hours"])
    prediction = model.predict([[hours]])

    return jsonify({
        "predicted_marks": float(prediction[0])
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)