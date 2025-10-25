import mysql.connector
import os

class Database:
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'db')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', 'root')
        self.database = os.getenv('DB_NAME', 'calculadora')

    def get_connection(self):
        conn = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )
        return conn
