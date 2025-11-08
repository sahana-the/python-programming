import sqlite3
try:
    connection = sqlite.connect("sahana1.db")
    cursor = connection.cursor()
    filter_query =( "SELECT name,email,course,cgpa FROM student ")
    result = cursor.fetchall()