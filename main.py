contacts = {}

def add():
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    if name:
        contacts[name.lower()] = {"name": name, "phone": phone, "email": email}
        print(f"✅ '{name}' added.")
    else:
        print("Name cannot be empty.")

def view():
    if not contacts:
        print("No contacts found.")
        return
    print(f"\n{'Name':<20} {'Phone':<15} {'Email'}")
    print("-" * 55)
    for c in contacts.values():
        print(f"{c['name']:<20} {c['phone']:<15} {c['email']}")

def search():
    name = input("Search name: ").strip().lower()
    c = contacts.get(name)
    if c:
        print(f"\n  Name : {c['name']}")
        print(f"  Phone: {c['phone']}")
        print(f"  Email: {c['email']}")
    else:
        print("Contact not found.")

def delete():
    name = input("Name to delete: ").strip().lower()
    if name in contacts:
        del contacts[name]
        print("✅ Contact deleted.")
    else:
        print("Contact not found.")

def menu():
    print("=" * 35)
    print("      📒 Contact Book")
    print("=" * 35)

    while True:
        print("\n1. Add Contact")
        print("2. View All")
        print("3. Search")
        print("4. Delete")
        print("5. Quit")
        choice = input("\nChoose (1-5): ").strip()

        if choice == '1': add()
        elif choice == '2': view()
        elif choice == '3': search()
        elif choice == '4': delete()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
