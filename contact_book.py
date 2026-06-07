contacts = {}

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print("Contact added successfully!\n")


def search_contact():
    name = input("Enter name to search: ")
    try:
        print(f"{name} is {contacts[name]}'s number\n")
    except KeyError:
        print("Contact not found.\n")


def delete_contact():
    name = input("Enter name to delete: ")
    try:
        del contacts[name]
        print("Contact deleted successfully!\n")
    except KeyError:
        print("Contact does not exist.\n")


def view_contacts():
    if len(contacts) == 0:
        print("No contacts saved.\n")
    else:
        print("\nContact List:")
        for name, phone in contacts.items():
            print(f"{name} : {phone}")
        print()


while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. View All Contacts")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        search_contact()

    elif choice == "3":
        delete_contact()

    elif choice == "4":
        view_contacts()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice\n")