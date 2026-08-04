from flask import jsonify
from my_sql_connector import db_connection
from tabulate import tabulate
def get_orders(connection):
    cursor = connection.cursor()
    # -- SELECT ORDER_ID, PRODUCT_ID, QUANTITY, TOTAL_PRICE FROM ORDER_DETAILS;
    query = """
    SELECT * FROM orders;
    """
    cursor.execute(query)

    results = cursor.fetchall()
    orders = []

    headers = ["ORDER_ID", "CUSTOMER_NAME", "TOTAL_PRICE", "TIME"]
    print(tabulate(results, headers=headers, tablefmt="grid"))  

    # return jsonify(orders)  

def insert_order(connection, order):
    cursor = connection.cursor()

    query = """
    INSERT INTO orders (ORDER_ID, CUSTOMER_NAME, TOTAL_PRICE, TIME)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (order["order_id"], order["customer_name"], order["total_price"], order["time"]))
    cursor.close()
    # cursor.commit()
    return "Order inserted successfully!"

def delete_order(connection, prod_id):
    cursor = connection.cursor()

    query = """
    DELETE FROM orders
    WHERE ORDER_ID = %s;
    """
    cursor.execute(query, (prod_id))
    cursor.close()
    # cursor.commit()
    return "Order deleted successfully!"

if __name__ == "__main__":
    connection = db_connection()
    get_orders(connection)