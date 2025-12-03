from flask import Flask, request
import requests

app = Flask(__name__)

TELEGRAM_BOT_TOKEN = "8237502728:AAFv2Sk2cBym-63tSYxSSHf6pj9BR1WpOQc"
CHAT_ID = "6857715689"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    message = data.get("message", "Alert received but no message set")

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}

    requests.post(url, json=payload)

    return {"status": "ok"}

@app.route("/")
def home():
    return "S/R Breakout Bot Webhook Running!"

if __name__ == "__main__":
    app.run()
