# Simple Contact Management System

contacts = {}

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()

    if name == "" or phone == "":
        print("Name or phone cannot be empty")
        return

    contacts[name] = phone
    print("Contact added")

def view_contacts():
    if not contacts:
        print("No contacts found")
        return

    for name, phone in contacts.items():
        print(name, ":", phone)

def search_contact():
    key = input("Enter name to search: ").lower()
    for name, phone in contacts.items():
        if key in name.lower():
            print(name, ":", phone)

def menu():
    while True:
        print("\n1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            break
        else:
            print("Invalid choice")

menu()
