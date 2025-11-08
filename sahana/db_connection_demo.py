import sqlite3
try:
    # connect to the datebase
    connection = sqlite3.connect("sahana1_db.db")
    cursor = connection.cursor()
    # slect and print data
    cursor .execute("select * FROM student")
    print("students in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"sqlite error: {e}")
finally:
    if connection:
        connection.close()
