contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        name = input("Enter name: ").strip()
        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip()

        contacts[name] = {"phone": phone, "email": email}
        print("✅ Contact added successfully!")

    elif choice == "2":
        if not contacts:
            print("❌ No contacts found.")
        else:
            print("\nAll Contacts:")
            for name, info in contacts.items():
                print(f"Name: {name}")
                print(f" Phone: {info['phone']}")
                print(f" Email: {info['email']}")
                print("-" * 20)

    elif choice == "3":
        search_name = input("Enter name to search: ").strip()
        if search_name in contacts:
            info = contacts[search_name]
            print(f"Name: {search_name}")
            print(f" Phone: {info['phone']}")
            print(f" Email: {info['email']}")
        else:
            print("❌ Contact not found.")

    elif choice == "4":
        del_name = input("Enter name to delete: ").strip()
        if del_name in contacts:
            contacts.pop(del_name)
            print("🗑️ Contact deleted.")
        else:
            print("❌ Contact not found.")

    elif choice == "5":
        print("👋 Exiting Contact Book. Bye!")
        break

    else:
        print("❌ Invalid choice. Try again.")