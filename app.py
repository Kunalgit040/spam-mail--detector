import os
import joblib
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Load the pre-trained model once at startup
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    email_text = ""

    if request.method == "POST":
        email_text = request.form.get("email_text", "")
        if email_text.strip():
            prediction = model.predict([email_text])[0]
            result = "SPAM EMAIL" if prediction == 1 else "NOT SPAM"

    return render_template("index.html", result=result, email_text=email_text)


@app.route("/predict", methods=["POST"])
def predict_api():
    """JSON API endpoint: POST {"email": "..."} -> {"spam": true/false, "label": "..."}"""
    data = request.get_json(silent=True) or {}
    email_text = data.get("email", "")

    if not email_text.strip():
        return jsonify({"error": "No email text provided"}), 400

    prediction = model.predict([email_text])[0]
    return jsonify({
        "spam": bool(prediction == 1),
        "label": "SPAM EMAIL" if prediction == 1 else "NOT SPAM"
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
