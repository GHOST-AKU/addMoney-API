import json
import os
from urllib.request import Request, urlopen


def addMoney(amount):
    endpoint = os.getenv('UNIVERSE_FINANCE_URL', 'https://financeuniverse.ghost-aku-ai.workers.dev')
    with urlopen(Request(f'{endpoint}/addMoney/{amount}', method='POST')) as response:
        return json.load(response)
