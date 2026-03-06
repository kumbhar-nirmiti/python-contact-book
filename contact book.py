contact = {}

while True:
    print("\nARYA's CONTACT BOOK")
    print("1. Create new contact")
    print("2. View contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Search contact")
    print("6. Count contact")
    print("7. Exit book")

    choice = input("Enter your choice = ")

    if choice == '1':
        name = input("Enter your name = ")
        if name in contact:
            print(f"Contact name {name} already exists")
        else:
            age = int(input("Enter your age = "))
            email = input("Enter your email = ")
            mobile = input("Enter your mobile = ")

            contact[name] = {'age': age, 'email': email, 'mobile': mobile}
            print(f"Contact ({name}) has been created successfully!")

    elif choice == "2":
        name = input("Enter contact name to view = ")
        if name in contact:
            info = contact[name]
            print(f"Name: {name}")
            print(f"Age: {info['age']}")
            print(f"Email: {info['email']}")
            print(f"Mobile: {info['mobile']}")
        else:
            print("Contact not found")

    elif choice == "3":
        name = input("Enter contact name to update = ")
        if name in contact:
            age = int(input("Enter new age = "))
            email = input("Enter new email = ")
            mobile = input("Enter new mobile = ")

            contact[name] = {'age': age, 'email': email, 'mobile': mobile}
            print("Contact updated successfully!")
        else:
            print("Contact not found")

    elif choice == "4":
        name = input("Enter name to delete contact = ")
        if name in contact:
            del contact[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found")

    elif choice == "5":
        search_name = input("Enter a name to search contact = ")
        found = False
        for name, contact_info in contact.items():
            if search_name.lower() in name.lower():
                print(f"Found -> Name: {name}, Age: {contact_info['age']}, Mobile: {contact_info['mobile']}, Email: {contact_info['email']}")
                found = True
        if not found:
            print("No contact found with that name")

    elif choice == "6":
        print(f"Total contacts in your book: {len(contact)}")

    elif choice == "7":
        print("Good bye... Closing Arya's Contact Book")
        break

    else:
        print("Invalid input")

            

    
