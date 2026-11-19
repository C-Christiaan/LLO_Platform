import mysql.connector

verbinding = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="lloPlatform"
)

print("Verbonden met lloPlatform!")
verbinding.close()