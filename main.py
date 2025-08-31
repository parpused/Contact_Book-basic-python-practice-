from functions import *
from connection import *
while True:
    print("1. Add new contact \n2. View all contacts \n3. Search contact \n4. Delete contact \n5. Exit")
    choise = input("Enter your choise: ")
    match choise:
        case "1":
            add_contact()
        case "2":
            view_all()
        case "3":
            search_contact()
        case "4":
            delete_contact()
        case _:
            print("Exit successfully!")
            connection.close() 
            break       



    



