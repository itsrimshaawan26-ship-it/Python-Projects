# Simple Contact Book
# This program can add, view, search, and delete contacts.

contacts = {}

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add a new contact
    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        contacts[name] = phone
        print("Contact added!")

    # Show all contacts
    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found.")
        else:
            for name, phone in contacts.items():
                print(name, "-", phone)

    # Search for a contact
    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print("Phone number:", contacts[name])
        else:
            print("Contact not found.")

    # Delete a contact
    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found.")

    # Stop the program
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
