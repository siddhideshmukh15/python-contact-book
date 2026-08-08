contacts={}

while True:
    print("In Contact Book")
    print("1-'create contact' \n ,2-'view contact'\n , 3- 'update contact'\n ,4- 'Delete contact' \n , 5-'search contact'\n ,6-'count contact'\n, 7-Exit'")
    choice = input("Enter your choice=")

    if choice == "1":
        name= input("Enter your name=")
        if name in contacts:
            print(f"contact name {name} already exits!")
        else:
            age=input("Enter age=")
            email=input("Enter email=")
            mobile =input("Enter mobile number=")
            contacts[name]={'age': int(age), 'Email':email,'Mobile':mobile}
            print(f"contact name {name} has been created successfully!")
    elif choice == "2":
        name = input("Enter  contact name to view= ")
        if name in contacts:
            contact = contacts[name]
            print(f" 'Name': {name},'Age':{age},'Mobile number' :{mobile},'Email' :{email}")
        else:
            print("contact not found !")
    elif choice =="3":
        name = input ("Enter the name to update contact =")
        if name in contacts:
            contact=contacts[name]
            print(f"Name:{name},Age:{age},Mobile number:{mobile},Email:email")
        else:
            print("contact not found")
    elif choice=="4":
        name=input("Enter contact name to delete=")
        if name in contacts:
            del contacts[name]
            print(f"contact name {name} has been deleted successfully")
        else:
            print("contact not found")
    elif choice =="5":
        search_name= input("Enter contact name to search=")
        found=False
        for name,contact in contacts . items():
            if search_name.lower()in name .lower():
                print(f"found-name{name},Age:{age},mobile number:{mobile},email{email}")
                found=True
                if not found :
                    print(" No contact found with that name")
    elif choice=="6":
        print(f"Total contacts in your book:{len(contacts)}")
    elif choice =="7":
        print(" 'Good Bye'...(closing the program)")
        break
    else:
        print("Invalid input")
