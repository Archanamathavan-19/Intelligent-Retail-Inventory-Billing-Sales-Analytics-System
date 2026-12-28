import json
import gzip
from model import Product, ProductError, StockError
from storage import load_data, save_data, save_sale

def add_product(name, price, qty, ptype):
    data = load_data()
    data.append(Product(name, price, qty, ptype).to_dict())
    save_data(data)
    print("Product Added !!...")

def view_products():
    print(load_data())

def sell_product(name, qty):
    data = load_data()

    for p in data:
        if p["name"].lower() == name.lower():
            if qty <= 0 or p["quantity"] < qty:
                raise StockError("Invalid or insufficent stock!")

            p["quantity"] -=qty
            total = p["price"] * qty
            save_data(data)
            save_sale({"name": name, "total": total})
            print("Bill Amount:", total)
            return

    raise ProductError("Product Not Found!")

def low_stock():
    for p in load_data():
        if p["quantity"] == 0:
            print(p)

def product_names():
    for p in load_data():
        print(p["name"])

def stock_status():
    for p in load_data():
        print(p["name"], p["quantity"])

def total_revenue():
    with open("sales.jsonl", "r") as f:
        total = sum(json.loads(line)["total"] for line in f if line.strip())
    print("Total Revenue:", total)

def recent_sales():
    try:
        with open("sales.jsonl") as f:
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("No Sales Found!")

def compress_sales():
    try:
        with open("sales.jsonl", "rb") as f:
            with gzip.open("sales_backup.gz", "wb") as z:
                z.write(f.read())
            print("Sales Compressed!")
    except FileNotFoundError:
        print("No Sales Found!")
