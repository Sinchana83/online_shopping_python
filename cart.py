cart = []

def add_to_cart(product):
    cart.append(product)
    print(product["name"], "added to cart")

def view_cart():
    total = 0
    print("\nYour Cart:")
    
    for item in cart:
        print(item["name"], "-", item["price"])
        total += item["price"]

    print("Total Price:", total)

def checkout():
    total = 0
    
    for item in cart:
        total += item["price"]

    print("\nTotal amount to pay:", total)
    print("Order placed successfully!")