import mysql.connector

verbinding = mysql.connector.connect(
    host="localhost",
    user="bit_academy",
    password="bit_academy",
    database="lloPlatform"
)

print("Verbonden met lloPlatform!")
verbinding.close()