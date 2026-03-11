import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="PRAVIN@1040",
        database="complaint_system"
    )
    return connection