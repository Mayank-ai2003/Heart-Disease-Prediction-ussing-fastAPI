import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_json(filename):
    path = os.path.join(BASE_DIR, "models", filename)

    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ File not found: {path}")

    with open(path) as f:
        return json.load(f)

COLUMNS = load_json("heart_columns.json")
THRESHOLD_XGB = load_json("heart_threshold.json")["threshold"]

# import json
# import os

# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# def load_json(filename):
#     path = os.path.join(BASE_DIR, "models", filename)

#     if not os.path.exists(path):
#         raise FileNotFoundError(f"File not found: {path}")

#     with open(path) as f:
#         return json.load(f)

# COLUMNS = load_json("heart_columns.json")
# THRESHOLD = load_json("heart_threshold.json")["threshold"]