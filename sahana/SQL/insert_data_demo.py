import sqlite3
try:
    connection = sqlite3.connect("sahana1.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student (name,email,course,cgpa) VALUES(?,?,?,?)
        """
    studet_data = ("sahana","sahabalapng@gmail.com","AIDS","8.9")
    cursor.execute(insert_data_query,studet_data)
    connection.commit()
    print("Student record insert successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()


