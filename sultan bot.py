
import requests

TOKEN = "8654234502:AAFPGRYT9bOyA1tDG7rOYGf-heYSAbj6nBk"
CONTACT_LINK = "https://t.me/sultanmoviesstore"

URL = f"https://api.telegram.org/bot{TOKEN}/"

def send_welcome(chat_id):
    text = (
        "🎬 Barka da zuwa Sultan Movies Store!\n\n"
        "Muna tura fina finan indian hausa fassarar kowanne kamfani  HD Quality.\n"
        "domin Samun kowanne film da kake bukata, "
        "zaka iya yi mana magana da wanan link dake kasa .\n\n"
        "Ka fada mana film din da kake bukata mu tura ma. "
        "Mun gode da zaɓar mu!"
    )

    keyboard = {
        "inline_keyboard": [[
            {
                "text": "📩 DANNA WANNAN LINK ",
                "url": "https://t.me/sultanmoviesstore"
            }
        ]]
    }

    requests.post(URL + "sendMessage", data={
        "chat_id": chat_id,
        "text": text,
        "reply_markup": __import__("json").dumps(keyboard)
    })

offset = None

print("Sultan Movies Store yana aiki!")

while True:
    updates = requests.get(
        URL + "getUpdates",
        params={"offset": offset, "timeout": 30}
    ).json()

    for update in updates.get("result", []):
        offset = update["update_id"] + 1

        message = update.get("message")

        if message and message.get("text") == "/start":
            send_welcome(message["chat"]["id"])
