from flask import jsonify
from my_sql_connector import db_connection
from tabulate import tabulate
def get_order_details(connection):
    cursor = connection.cursor()
    # -- SELECT ORDER_ID, PRODUCT_ID, QUANTITY, TOTAL_PRICE FROM ORDER_DETAILS;
    query = """
    SELECT * FROM order_details;
    """
    cursor.execute(query)

    results = cursor.fetchall()
    orders = []
    for r in results:     
        orders.append({
            "order_id": r[0],
            "product_id": r[1],
            "quantity": r[2],
            "total_price": r[3]
        })  

    headers = ["ORDER_ID", "PRODUCT_ID", "QUANTITY", "TOTAL_PRICE"]
    print(tabulate(results, headers=headers, tablefmt="grid"))  

    # return jsonify(orders)  

def insert_order_details(connection, prod):
    cursor = connection.cursor()

    query = """
    INSERT INTO order_details (ORDER_ID, PROD_ID, QUANTITY, TOTAL_PRICE)
    VALUES (%s, %s, %s, %s)
    """
    
    cursor.execute(query, (prod["order_id"], prod["product_id"], prod["quantity"], prod["total_price"]))
    cursor.close()
    # cursor.commit()
    return "Order details inserted successfully!"

def delete_order_details(connection, prod_id):
    cursor = connection.cursor()

    query = """
    DELETE FROM order_details
    WHERE ORDER_ID = %s;
    """
    cursor.execute(query, (prod_id,))
    cursor.close()
    # cursor.commit()
    return "Order details deleted successfully!"

if __name__ == "__main__":
    connection = db_connection()
    get_order_details(connection)
    insert_order_details(connection, {
        "order_id": 4, # This will now work!
        "product_id": 1,
        "quantity": 10,
        "total_price": 100
    })
    insert_order_details(connection, {
        "order_id": 5,
        "product_id": 2,
        "quantity": 10,
        "total_price": 500
    })
    get_order_details(connection)
    delete_order_details(connection, 1)
