Contact = {}

def main_menu():
    print("\n----- Contact Book Menu -----")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("-----------------------------\n")

def add_contact():
    name = input("Enter Contact Name: ")
    if name in Contact:
        print(f"Error: Contact with name '{name}' already exists.")
        return

    email = input("Enter Contact Email: ").strip()
    phone = input("Enter Contact Phone: ").strip()

    Contact[name] = {"phone": phone, "email": email}
    print(f"\n[SUCCESS] '{name}' has been added to your contact book.")

def view_contact():
    if Contact:
        print("\n---- All Contacts List ----")
        for name, details in Contact.items():
            print(f"Name:  {name}")
            print(f"Phone: {details['phone']}")
            print(f"Email: {details['email']}")
            print("-------------------------")
    else:
        print("\nYour Contact Book is EMPTY. Add some contacts first!")

def search_contact():
    name_to_search = input("Enter the Name of the Contact you want to Search: ")

    if name_to_search in Contact:
        details = Contact[name_to_search]
        print(f"\n------ Contact Details for {name_to_search} ------")
        print(f"Name:  {name_to_search}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")
        print("------------------------------------------")
    else:
        print(f"\n[NOT FOUND] Contact '{name_to_search}' was not found.")

def edit_contact():
    name_to_edit = input("Enter the Name of the Contact you want to Edit: ")

    if name_to_edit in Contact:
        print(f"Editing Contact: {name_to_edit}")
        new_phone = input("Enter new Phone Number (press Enter to skip): ").strip()
        new_email = input("Enter new Email (press Enter to skip): ").strip()

        if new_phone:
            Contact[name_to_edit]["phone"] = new_phone
        if new_email:
            Contact[name_to_edit]["email"] = new_email

        print(f"\n[SUCCESS] Contact '{name_to_edit}' has been updated.")
    else:
        print(f"\n[NOT FOUND] Contact '{name_to_edit}' is Not Found.")

def delete_contact():
    name_to_delete = input("Enter the name of the contact you want to Delete: ").strip().title()

    if name_to_delete in Contact:
        del Contact[name_to_delete]
        print(f"\n[SUCCESS] '{name_to_delete}' is successfully deleted.")
    else:
        print(f"\n[NOT FOUND] Contact '{name_to_delete}' is Not Found.")


if __name__ == "__main__":
    print("Welcome to your Python Contact Book!")
    while True:
        main_menu()
        choice = input("Enter Your Choice (1 - 6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contact()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            edit_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\nThank you for using the Contact Book. Goodbye!")
            break
        else:
            print("\n[ERROR] Invalid Choice. Please enter a number between 1 and 6.")

