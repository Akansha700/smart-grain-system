import json, os
import numpy as np

FILE = "records.json"

def convert(o):
    if isinstance(o, np.integer):
        return int(o)
    elif isinstance(o, np.floating):
        return float(o)
    elif isinstance(o, np.ndarray):
        return o.tolist()
    return o

def save(data):
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump([], f)

    with open(FILE) as f:
        d = json.load(f)

    d.append(data)

    with open(FILE, "w") as f:
        json.dump(d, f, indent=2, default=convert)

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)