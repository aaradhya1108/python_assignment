import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1108",
    database="class"
)

cursor = conn.cursor()
print("Connected Successfully!")

cursor.execute("CREATE DATABASE IF NOT EXISTS school")
print("Database created!")
cursor.execute("USE school")
print("Using database school")