
import json
import os

DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "expenses.json")


def create_data_file():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(DATA_FILE):
        default_data = {
            "group_name": "",
            "members": [],
            "expenses": []
        }

        with open(DATA_FILE, "w") as file:
            json.dump(default_data, file, indent=4)


def load_data():
    create_data_file()

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid data format")

        data.setdefault("group_name", "")
        data.setdefault("members", [])
        data.setdefault("expenses", [])

        return data

    except (json.JSONDecodeError, ValueError):
        print("Warning: Invalid JSON file. Starting with empty data.")

        return {
            "group_name": "",
            "members": [],
            "expenses": []
        }


def save_data(data):
    create_data_file()

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
