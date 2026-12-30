import json
import os

FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "data.json"
)


def load_data():

    if not os.path.exists(FILE_PATH):
        return {"students": [], "courses": []}

    with open(FILE_PATH, "r") as file:
        return json.load(file)


def save_data(data):

    with open(FILE_PATH, "w") as file:
        json.dump(data, file, indent=4)