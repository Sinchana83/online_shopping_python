users = {}

def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    users[username] = password
    print("Registration successful!")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("Login successful!")
        return True
    else:
        print("Invalid credentials")
        return False