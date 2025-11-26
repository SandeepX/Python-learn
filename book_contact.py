import json
import os
import csv

FILE_NAME = "contacts.json"
CSV_FILE_NAME = "contacts.csv"

def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def export_to_csv(contacts):
    if not contacts:
        print("No contacts to export.")
        return

    folder = input("Enter folder path to save CSV (leave blank for current folder): ").strip()
    if folder and not os.path.exists(folder):
        os.makedirs(folder)

    file_path = os.path.join(folder if folder else ".", "contacts.csv")

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
        writer.writeheader()
        writer.writerows(contacts)

    print(f"✅ Contacts exported successfully to: {os.path.abspath(file_path)}")

def import_from_csv():
    if not os.path.exists(CSV_FILE_NAME):
        return []

    with open(CSV_FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        contacts = [row for row in reader]

    save_contacts(contacts)
    print("f Contacts imported successfully!")

    return contacts

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\nContacts:")
    for contact in contacts:
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print("-" * 20)

def search_contact(contacts):
    keyword = input("\n Enter name or phone number to search: ").lower()

    results = []
    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            results.append(contact)

    if results:
        print("\nSearch Results:")
        for contact in results:
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print("-" * 20)
    else:
        print("No matching contacts found.")

def delete_contact(contacts):
    view_contacts()
    if not contacts:
        return
    try:
        contact_number = int(input("\n Enter contact number to delete: "))
        if 1 <= contact_number <= len(contacts):
            deleted_contact = contacts.pop(contact_number - 1)
            save_contacts(contacts)
            print(f"Contact '{deleted_contact['name']}' deleted successfully!")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")

def show_menu():
    print("\n===== CONTACT BOOK MENU =====")
    print("1. View Contacts")
    print("2. Add Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Export Contacts to CSV")
    print("6. Import Contacts from CSV")
    print("7. Exit")

def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("\n Enter your choice:")

        if choice == "1":
            view_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            export_to_csv(contacts)
        elif choice == "6":
            contacts = import_from_csv()
        elif choice == "7":
            print("\n👋 Exiting Contact Book. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()