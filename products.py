products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Smartphone", "price": 20000},
    3: {"name": "Headphones", "price": 2000},
    4: {"name": "Keyboard", "price": 1000},
    5: {"name": "Mouse", "price": 500}
}

def display_products():
    print("\nAvailable Products:")
    for pid, details in products.items():
        print(pid,"-", details["name"], "-", details["price"])