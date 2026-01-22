import requests
import os
from dotenv import load_dotenv

load_dotenv()

class CallMeBot:
    def __init__(self):
        self.__base_url = 'https://api.callmebot.com/whatsapp.php'
        self.__api_key = os.getenv('CALLMEBOT_API_KEY')
        self.__phone = os.getenv('TELL_ME_NUMBER')

    def send_message(self, message):
        url = f'{self.__base_url}?phone={self.__phone}&text={message}&apikey={self.__api_key}'
        print(f'URL enviada: {url}')  # DEBUG
        response = requests.get(url=url)
        print(f'Resposta: {response.text}')  # DEBUG
        return response.text
