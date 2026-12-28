import json

def load_data():
    try:
        with open("products.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data(data):
    with open("products.json", "w") as f:
        json.dump(data, f, indent=4)

def save_sale(sale):
    with open("sales.jsonl", "a") as f:
        f.write(json.dumps(sale) + "\n")