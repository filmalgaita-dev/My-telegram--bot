
import os
import json
import requests
from flask import Flask, request

TOKEN = os.environ.get("8654234502:AAFPGRYT9bOyA1tDG7rOYGf-heYSAbj6nBk")
URL = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

def send_welcome(chat_id):
    text = (
        "🎬 Barka da zuwa Sultan Movies Store!\n\n"
        "Muna tura fina finan Indian Hausa fassarar "
        "kowanne kamfani HD Quality.\n"
        "Domin samun kowanne film da kake bukata, "
        "zaka iya yi mana magana da link dake kasa.\n\n"
        "Ka fada mana film din da kake bukata mu tura ma. "
        "Mun gode da zaɓar mu!"
    )

    keyboard = {
        "inline_keyboard": [[
            {
                "text": "📩 DANNA WANNAN LINK",
                "url": "https://t.me/sultanmoviesstore"
            }
        ]]
    }

    requests.post(URL + "sendMessage", data={
        "chat_id": chat_id,
        "text": text,
        "reply_markup": json.dumps(keyboard)
    }, timeout=30)

@app.route("/", methods=["GET"])
def home():
    return "Sultan Movies Store Bot yana aiki!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.get_json()

    message = update.get("message", {})

    if message.get("text") == "/start":
        send_welcome(message["chat"]["id"])

    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
