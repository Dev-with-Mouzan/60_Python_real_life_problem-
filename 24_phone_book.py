# Problem 24: Phone Book
# Build a menu-driven phone book with options: add contact, search by name, delete contact, show all. Run until the user chooses exit. Use a dictionary.

contacts = {}

while True:
    print("1. Add 2. Search 3. Delete 4. Show All 5. Exit")
    choice = input()
    if choice == '1':
        name = input("Name: ")
        number = input("Number: ")
        contacts[name] = number
    elif choice == '2':
        name = input("Name: ")
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("Not found")
    elif choice == '3':
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
    elif choice == '4':
        for name, number in contacts.items():
            print(f"{name}: {number}")
    elif choice == '5':
        break