import json
import time

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def measure_latency(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return result, end - start
    return wrapper
