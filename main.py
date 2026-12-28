from service import (
    add_product,
    view_products,
    sell_product,
    low_stock,
    product_names,
    stock_status,
    total_revenue,
    recent_sales,
    compress_sales,
)
from model import ProductError, StockError 

def display_menu():
    print("====== RETAIL MANAGEMENT SYSTEM ======")
    print("1. Add Standard Product")
    print("2. View Product")
    print("3. Sell Product")
    print("4. View Low Stock Products")
    print("5. View Product Names")
    print("6. View Stock Status")
    print("7. View Total Sales Revenue")
    print("8. View Recent Sales")
    print("9. Compress Sales Records")
    print("10. Exit")

while True:
    display_menu()
    choice = input("Enter Choice: ")

    try:
        if choice == "1":
           name = input("Product Name:")
           price = float(input("Price:"))
           qty = int(input("Quantity:"))
           add_product(name, price, qty, "Standard")
                       
        elif choice == "2":
            view_products()

        elif choice == "3":
            name = input("Product Name:")
            qty = int(input("Quantity:"))
            sell_product(name, qty)
        
        elif choice == "4":
            low_stock()

        elif choice == "5":
            product_names()

        elif choice == "6":
            stock_status()

        elif choice == "7":
            total_revenue()

        elif choice == "8":
            recent_sales()

        elif choice == "9":
            compress_sales()

        elif choice == "10":
            print("Thank You !!!!...")
            break

        else:
            print("Invalid Choice!")

    except (ValueError, ProductError, StockError) as e:
        print("Error:", e)
