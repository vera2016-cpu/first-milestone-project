contacts = []  

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    fav_input = input("Is this a favorite contact? (yes/no): ").lower()
    favorite = True if fav_input == "yes" else False

    contact = {"Name": name, "Phone": phone, "Favorite": favorite}
    contacts.append(contact)  
    print("✅ Contact added!\n")


def view_contacts():
    if not contacts:
        print("No contacts found.\n")
        return
    

    print("\n--- Contact List ---")
    for i, contact in enumerate(contacts, 1):
        fav_status = "⭐" if contact["Favorite"] else ""
        print(f"{i}. {contact['Name']} - {contact['Phone']} {fav_status}")
    print()


def update_contact():
    name = input("Enter the name of the contact to update: ")
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            new_phone = input("Enter new phone number: ")
            fav_input = input("Is this a favorite contact? (yes/no): ").lower()
            favorite = True if fav_input == "yes" else False
            contact["Phone"] = new_phone
            contact["Favorite"] = favorite
            print("Contact updated successfully!\n")
            return
    print("Contact not found.\n")


def delete_contact():
    name = input("Enter the name of the contact to delete: ")
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            contacts.remove(contact)
            print(f"{name} has been deleted.\n")
            return
    print("Contact not found.\n")
def search_contact():
    name = input("Enter the name to search: ")
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            fav_status = "⭐" if contact["Favorite"] else ""
            print(f"Found: {contact['Name']} - {contact['Phone']} {fav_status}\n")
            return
        print("Contact not found.\n")
def mark_favorite():
    name = input("Enter the name of the contact to mark as favorite: ")
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            contact["Favorite"] = True
            print(f"{contact['Name']} is now marked as favorite ⭐\n")
            return
        print("Contact not found.\n")
def unmark_favorite():
    name = input("Enter the name of the contact to unmark as favorite: ")
    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            contact["Favorite"] = False
            print(f"{contact['Name']} is no longer a favorite.\n")
            return
    print("Contact not found.\n")
while True:
    print("Phone Book Menu")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact by Name")
    print("6. Mark Contact as Favorite")
    print("7. Unmark Contact as Favorite")
    print("8. Quit")

    choice = input("Choose an option (1-8): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        print("contacts")
        view_contacts()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        search_contact()
    elif choice == "6":
        mark_favorite()
    elif choice == "7":
        unmark_favorite()
    elif choice == "8":
        print("Exiting phone book. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.\n")


