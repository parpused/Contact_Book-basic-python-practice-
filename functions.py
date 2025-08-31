from connection import *

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter phone: ")
    cursor.execute(
        "INSERT INTO contacts (name, phone) VALUES (?, ?)",
        (name,phone)
    )
    connection.commit()
    print("contact added successfully!")

def search_contact():
    while True:
        option = input("Search by 'name' or by 'phone': ")
        
        if option == 'name':
            name = input('Enter Name: ')
            cursor.execute(
                "SELECT * FROM contacts WHERE name LIKE ?", (name + "%",)
            )
            results = cursor.fetchall()
            if results:
                for row in results:   
                    print(row)
            else:
                print("No Name Found")
            break
        
        elif option == 'phone':
            phone = input('Enter phone: ')
            cursor.execute(
                "SELECT * FROM contacts WHERE phone LIKE ?", (phone + "%",)
            )
            results = cursor.fetchall()
            if results:
                for row in results:   
                    print(row)
            else:
                print("No Phone Found")
            break
        else:
            print('Invalid option')

def update_contact():
    view_all()
    while True:
        option = input("What you want to update 'name' or 'phone' ?: ") 
        if option == "name":
            id_name = input("Enter id where you ewant to change name: ")
            new_name = input("Enter New Name: ") 
            cursor.execute( "UPDATE contacts SET name = ? WHERE id = ?",(new_name,id_name) ) 
            connection.commit() 
            print("Name update successfully") 
            break 
        elif option == "phone": 
            id_phone = input("Enter id where you want to change the phone: ") 
            new_phone = input("Enter New phone: ") 
            cursor.execute( "UPDATE contacts SET phone = ? WHERE id = ?",(new_phone,id_phone) ) 
            connection.commit() 
            print("Phone update successfully") 
            break 
        else: print("Invalid option"); 

def view_all():
    cursor.execute("SELECT * FROM contacts")
    for row in cursor:
        print(row)

def delete_contact():
    view_all()
    id = input("Enter id that you want to delete: ")
    cursor.execute("SELECT * FROM contacts WHERE id = ?", (id,))
    result = cursor.fetchone()
    if not result:
        print("No contact found with that ID.")
    else:
        confirm = input(f"Are you sure you want to delete contact with id:{id} ? (y/n): ")
        if confirm == "y":
            cursor.execute("DELETE FROM contacts WHERE id = ?",(id,))
            connection.commit()
            print("ID deleted successfully")
        else:
            print("ID was not deleted!")
