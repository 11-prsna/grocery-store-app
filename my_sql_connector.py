import mysql.connector

__connection = None

def db_connection():
    global __connection
    if not __connection:
        __connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="Prsna@1819",
            database="GROCERY_STORE_DB"
        )

    return __connection


