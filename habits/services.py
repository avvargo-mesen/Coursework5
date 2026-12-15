import requests
from django.conf import settings



def send_telegram_message(chat_id, message):
    params = {'chat_id': chat_id,'text': message}
    URL = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.get(URL, params=params)

