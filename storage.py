import json
import os

FILE_DATA = "data.json"

DATA_DEFAULT = {
    "saldo": 0,
    "transaksi": [],
    "tugas": [],
    "jadwal": []
}

def load_data():
    if not os.path.exists(FILE_DATA):
        return DATA_DEFAULT.copy()
    else:
        with open(FILE_DATA, "r") as f:
            return json.loads(f)

def save_data(data):
    with open(FILE_DATA, "w") as f:
        return json.dump(data, f, indent = 4)