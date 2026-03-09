import products
import cart
import users

while True:
    print("\n1 Register")
    print("2 Login")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        users.register()

    elif choice == "2":
        if users.login():

            while True:
                print("\n1 View Products")
                print("2 Add to Cart")
                print("3 View Cart")
                print("4 Checkout")
                print("5 Logout")

                option = input("Enter option: ")

                if option == "1":
                    products.display_products()

                elif option == "2":
                    pid = int(input("Enter product ID: "))
                    product = products.products.get(pid)

                    if product:
                        cart.add_to_cart(product)
                    else:
                        print("Invalid product")

                elif option == "3":
                    cart.view_cart()

                elif option == "4":
                    cart.checkout()

                elif option == "5":
                    break

    elif choice == "3":
        break