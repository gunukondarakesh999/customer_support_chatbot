from flask import Flask, request, jsonify, render_template
import pickle, pandas as pd

app = Flask(__name__)

# Load model & data
clf = pickle.load(open("chat_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
df = pd.read_csv("data/faq.csv")
responses = dict(zip(df["intent"], df["response"]))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").lower()
    X = vectorizer.transform([user_msg])
    intent = clf.predict(X)[0]
    reply = responses.get(intent, "Sorry, I didn’t understand that.")
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
