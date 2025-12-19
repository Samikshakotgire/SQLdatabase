import sqlite3

# Delete if exists, create fresh
try:
    conn = sqlite3.connect("student.db")
    conn.execute("DROP TABLE IF EXISTS STUDENT")
    print("Dropped existing STUDENT table")
except:
    pass

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# Safe table creation
cursor.execute("""
CREATE TABLE STUDENT(
    NAME VARCHAR(25), 
    CLASS VARCHAR(25),
    SECTION VARCHAR(25), 
    MARKS INT
)
""")

# Insert records
records = [
    ('Paul', 'Senior AI Engineer', 'A', 100),
    ('Adarsh', 'Software Developer', 'A', 95),
    ('Filip', 'Senior AI Scientist', 'A', 100),
    ('Frankie', 'Senior AI Engineer', 'A', 100),
    ('Jerry', 'AI Engineer', 'A', 100)
]

for record in records:
    cursor.execute('INSERT INTO STUDENT VALUES(?, ?, ?, ?)', record)

conn.commit()

# Verify
cursor.execute('SELECT * FROM STUDENT')
print("✅ STUDENT table created with data:")
for row in cursor.fetchall():
    print(row)

conn.close()
print("✅ student.db ready for Streamlit!")
