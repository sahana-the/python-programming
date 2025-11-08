import sqlite3
try:
    connection = sqlite3.connect("sahana1.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student (name,email,course,cgpa) VALUES(?,?,?,?)
        """
    studet_records= [
        ("sahana11","sahabalapng@gmail.com","AIDS",8.5),
        ("priya","priya26@gmail.com","CSE",9.3),
        ("nethra","nira16@gmail.com","AIML",9.6)
        ]
    cursor.executemany(insert_data_query,studet_records)
    connection.commit()
    print("Student record insert successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()