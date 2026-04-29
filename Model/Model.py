import requests
import json
import os
from datetime import datetime

class CurrencyModel:
    def __init__(self):
        self.api_url = 'https://api.privatbank.ua/p24api/pubinfo?exchange&coursid=5'
        self.log_file = 'transactions.json'
        self._init_log()

    def _init_log(self):
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                json.dump([], f)

    def get_rates(self):
        try:
            response = requests.get(self.api_url, timeout=5)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None

    def log_transaction(self, ccy, amount, result):
        entry = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "currency": ccy,
            "input_uah": amount,
            "received": round(result, 2)
        }
        try:
            with open(self.log_file, 'r+') as f:
                data = json.load(f)
                data.append(entry)
                f.seek(0)
                json.dump(data, f, indent=4)
        except:
            pass