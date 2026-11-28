import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "commands.json"


def load_commands():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["commands"]

