from flask import jsonify
from my_sql_connector import db_connection
from tabulate import tabulate

from flask import jsonify
from tabulate import tabulate

def insert_customer(connection, data):
    cursor = connection.cursor()

    query = """
    INSERT INTO CUSTOMER (CUSTOMER_NAME, PHONE, ADDRESS)
    VALUES (%s, %s, %s);
    """

    values = (
        data.get("name"),
        data.get("phone"),
        data.get("address")
    )

    cursor.execute(query, values)
    connection.commit()

    return jsonify({
        "message": "Customer added successfully",
        "status": "success"
    })


def get_customers(connection):
    cursor = connection.cursor()

    query = """
    SELECT CUSTOMER_ID, CUSTOMER_NAME, PHONE, ADDRESS
    FROM CUSTOMER;
    """

    cursor.execute(query)
    results = cursor.fetchall()

    customers = []
    for r in results:
        customers.append({
            "id": r[0],
            "name": r[1],
            "phone": r[2],
            "address": r[3]
        })

    headers = ["CUSTOMER_ID", "CUSTOMER_NAME", "PHONE", "ADDRESS"]
    print(tabulate(results, headers=headers, tablefmt="grid"))

    return jsonify(customers)

if __name__ == "__main__":
    connection = db_connection()
    get_customers(connection)