import sqlite3

## connect to sqlite
connection = sqlite3.connect("student.db")
## here student.db is the name of the database.

## create a cursor object to inset record, create table 
cursor = connection.cursor()

## create the table
table_info = """
create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT)
"""

## for executing the table_info
cursor.execute(table_info)

## Insert some more records
cursor.execute('''Insert Into STUDENT values('Paul', 'Senior AI Engineer', 'A', 100)''')
cursor.execute('''Insert Into STUDENT values('Adarsh', 'Software Developer', 'A', 95)''')
cursor.execute('''Insert Into STUDENT values('Filip', 'Senior AI Scientist', 'A', 100)''')
cursor.execute('''Insert Into STUDENT values('Frankie', 'Senior AI Engineer', 'A', 100)''')
cursor.execute('''Insert Into STUDENT values('Jerry', 'AI Engineer', 'A', 100)''')

## Display all the records
print("The inserted records are")
data = cursor.execute('''Select * from STUDENT''')

## traversing each and every row
for row in data:
    print(row)

## Commit your changes in the database
connection.commit()
connection.close()
