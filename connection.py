import pyodbc 

connection = pyodbc.connect(
    'Driver={SQL Server};'
    'Server=DESKTOP-7UJ3272\\SQLEXPRESS;'
    'Database=Contact_Book;'
    'Trusted_Connection=yes;'
)

cursor = connection.cursor()

