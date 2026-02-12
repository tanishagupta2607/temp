import json
import os

def read_json(filepath):
    if not os.path.exists(filepath):
        return {}
    
    with open(filepath, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def write_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)
