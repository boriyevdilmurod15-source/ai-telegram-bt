from flask import Flask, request, jsonify

app = Flask(__name__)

users = {}

@app.route("/")
def home():
    return "AI Bot ishlayapti 🚀"

@app.route("/payme-webhook", methods=["POST"])
def payme_webhook():
    data = request.json

    user_id = data.get("account", {}).get("user_id")

    if user_id:
        if user_id not in users:
            users[user_id] = {}

        users[user_id]["premium"] = True
        print("Premium berildi:", user_id)

    return jsonify({"result": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
