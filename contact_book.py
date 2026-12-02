print("========================================================")
print("Welcome to the contact book application")
print("========================================================")
contacts = []
while True:
    print("Please choose an option:")
    print("1. Add a contact")
    print("2. View contacts")
    print("3. Search for a contact")
    print("4. Delete a contact")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        name = input("Enter the contact's name: ")
        phone = input("Enter the contact's phone number: ")
        contact = [name, phone]
        contacts.append(contact)
        print(f"Contact {name} added successfully!")
    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts found.")
        else:
            print("Contacts:")
            for contact in contacts:
                print(f"Name: {contact[0]}, Phone: {contact[1]}")
    elif choice == "3":
        search_name = input("Enter the name of the contact to search for: ")
        found = False
        for contact in contacts:
            if contact[0].lower() == search_name.lower():
                print("Contact found:")
                print("Name:", contact[0])
                print("Phone:", contact[1])
                found = True
                break
            if not found:
                print("Contact not found.")
    elif choice == "4":
        delete_name = input("Enter the name of the contact to delete: ")
        found = False
        for contact in contacts:
            if contact[0].lower() == delete_name.lower():
                contacts.remove(contact)
                print("Contact deleted successfully.")
                found = True
                break
        if not found:
            print("Contact not found.")
    elif choice == "5":
        print("Exiting the contact book application. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
