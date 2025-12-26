from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import numpy as np
import pickle

app = Flask(__name__)
CORS(app)

# ---------- LOAD TRAINED ARTIFACTS ----------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# ---------- BUSINESS LOGIC ----------
def risk_band(score):
    if score < 40:
        return "Low Risk"
    elif score <= 60:
        return "Medium Risk"
    else:
        return "High Risk"

def analyst_action(band):
    return {
        "Low Risk": "Auto-approve with routine monitoring",
        "Medium Risk": "Enhanced due diligence recommended",
        "High Risk": "Immediate analyst investigation required"
    }[band]

# ---------- ROUTES ----------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    try:
        X = np.array([[
            int(data["Customer_Type"]),
            int(data["Is_PEP"]),
            int(data["On_Sanctions_List"]),
            float(data["Relationship_Risk_Score"]),
            float(data["Volume_Risk_Score"]),
            float(data["Pattern_Risk_Score"])
        ]])
    except Exception:
        return jsonify({"error": "Invalid input values"}), 400

    X_scaled = scaler.transform(X)

    prob_high_risk = model.predict_proba(X_scaled)[0][1]
    risk_score = round(prob_high_risk * 100, 2)

    band = risk_band(risk_score)

    return jsonify({
        "risk_score": risk_score,
        "risk_band": band,
        "analyst_action": analyst_action(band),
        "key_reasons": [
            "Customer profile similarity",
            "PEP / sanctions exposure",
            "Transaction behaviour alignment"
        ]
    })

if __name__ == "__main__":
    app.run(debug=True)
