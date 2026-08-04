import json


def load_users():
    with open("tests/test_data/users.json", "r") as file:
        return json.load(file)