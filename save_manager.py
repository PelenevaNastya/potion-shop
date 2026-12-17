import json
import os

SAVE_FILE = "save.json"

DEFAULT_DATA = {
    "coins": 0,
    "unlocked": ["cauldron_default", "painting_default"],
    "equipped_cauldron": "cauldron_default",
    "equipped_painting": "painting_default",
    "treats_count": 0,
    "hard_mode": False,
}

def load_save():
    if not os.path.exists(SAVE_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Перенос старого сохранения, если печенье уже было куплено
            if data.get("has_treats") and "treats_count" not in data:
                data["treats_count"] = 3
            for key, val in DEFAULT_DATA.items():
                if key not in data:
                    data[key] = val
            return data
    except Exception:
        return DEFAULT_DATA.copy()

def save_data(data):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
