
import requests
import json
import time

TOKEN = "8654234502:AAG8T8eU1FcSh5zZS3Dxw00i6O3bhIW9GtY"

CONTACT_LINK = "https://t.me/sultanmoviesstore"
URL = f"https://api.telegram.org/bot{TOKEN}/"


def reply(chat_id, message):
    requests.post(
        URL + "sendMessage",
        data={
            "chat_id": chat_id,
            "text": message
        }
    )


def welcome(chat_id):
    reply(
        chat_id,
        "🎬 Barka da zuwa SULTAN MOVIES STORE!\n\n"
        "Muna tura fina-finan Indian Hausa Fassara "
        "HD Quality.\n\n"
        "Farashin film N200 ne kawai.\n\n"
        "Me kake bukata a yau?\n\n"
        "1. Neman Film\n"
        "2. Sanin Farashi\n"
        "3. Tuntuɓar Ma'aikata\n\n"
        "Ka rubuta abin da kake bukata."
    )


def answer(chat_id, message):
    msg = message.lower().strip()

    if msg == "/start":
        welcome(chat_id)

    elif any(x in msg for x in ["sannu", "hello", "salamu", "assalamu"]):
        reply(chat_id, "Wa alaikumus salam! 😊 Barka da zuwa Sultan Movies Store. Me za mu taimaka maka?")

    elif any(x in msg for x in ["farashi", "nawa", "price", "kudi"]):
        reply(chat_id, "Farashin film N200 ne kawai. 🎬")

    elif any(x in msg for x in ["ina neman", "ina son", "neman film", "search film"]):
        reply(chat_id, "Madalla! Ka rubuta sunan film ɗin da kake nema.")

    elif any(x in msg for x in ["biya", "payment", "na biya"]):
        reply(chat_id, "Mun gode! Ka tuntubi ma'aikacinmu domin tabbatar da biyan kuɗinka.")

    elif any(x in msg for x in ["ma'aikaci", "admin", "contact", "magana"]):
        reply(chat_id, "Domin magana da ma'aikacinmu, danna nan:\n" + CONTACT_LINK)

    elif any(x in msg for x in ["nagode", "na gode", "thanks"]):
        reply(chat_id, "Mun gode da zaɓar Sultan Movies Store! ❤️")

    else:
        reply(chat_id, "Mun karɓi saƙonka. 😊 Don Allah ka bayyana abin da kake nema ko ka tuntubi ma'aikacinmu:\n" + CONTACT_LINK)


offset = None

print("SULTAN MOVIES STORE BOT YANA AIKI!")

while True:
    try:
        data = requests.get(
            URL + "getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=40
        ).json()

        for update in data.get("result", []):
            offset = update["update_id"] + 1

            message = update.get("message")

            if message and message.get("text"):
                answer(message["chat"]["id"], message["text"])

    except Exception as e:
        print("Kuskure:", e)
        time.sleep(5)
