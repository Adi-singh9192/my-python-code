#Create a Contact book using Dictionary in Python
#store data inn dictionary
#key:value pair(Name:Phone Number
#Add,search,delete, by taking input from user

contact_book = {}
def add_contact(name, phone):
    contact_book[name] = phone
    print(f"Contact {name} added.")
def search_contact(name):
    if name in contact_book:
        print(f"{name}: {contact_book[name]}")
    else:
        print(f"contact{name} is not found")
def delete_contact(name):
    if name in contact_book:
        del contact_book[name]
        print(f"delete {name} successfully")
    else:
        print(f"Contact {name} not found")
while True:
    print("\nContact book menu")
    print("1. Add Contact")
    print("2. Add Search")
    print("3. Add Delete")
    print("4.Exit")
    choice = input("Enter Your Choice[1-4]: ")
    if choice == "1":
        name = input("Enter Contact Name : ")
        Phone = input("Enter Contact Number : ")
        add_contact(name, Phone)
    elif choice == "2":
        name = input("Enter contact name to Search: ")
        search_contact(name)
    elif choice == "3":
        name = input("Enter Name to Contact Delete: ")
        delete_contact(name)
    elif choice == "4":
        print("Existing Contact Delete")
        break
    else:
        print("Invaild choice , Please Try Again.")