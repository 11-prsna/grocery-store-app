from flask import jsonify
from my_sql_connector import db_connection
from tabulate import tabulate
import mysql.connector

def get_all_products(connection):
    cursor = connection.cursor()

    query = """
    SELECT P.PROD_ID, P.PROD_NAME, U.UOM_NAME, P.PROD_PPU
    FROM PRODUCTS AS P
    JOIN UOM AS U 
    ON P.UOM_ID = U.UOM_ID;
    """
    cursor.execute(query)

    results = cursor.fetchall()

    headers = ["ID", "Name", "UOM", "Price"]
    print(tabulate(results, headers=headers, tablefmt="grid"))

    cursor.close()
    
    products = []
    for r in results:
        products.append({
            "id": r[0],
            "name": r[1],
            "uom": r[2],
            "price": r[3]
        })

    return jsonify(products)

def insert_product(connection, prod):
    cursor = connection.cursor()

    query = """
    INSERT INTO PRODUCTS (PROD_ID, PROD_NAME, UOM_ID, PROD_PPU)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (prod["pid"], prod["name"], prod["uom_id"], prod["ppu"]))
    cursor.close()
    # cursor.commit()
    return "Product inserted successfully!"

def delete_product(connection, prod_id):
    cursor = connection.cursor()

    query = """
    DELETE FROM products WHERE PROD_ID = %s;

    """
    cursor.execute(query, (prod_id,))
    cursor.close()
    # cursor.commit()
    return "Product deleted successfully!"

if __name__ == "__main__":
    connection = db_connection()

    get_all_products(connection)
    
    # products = [{"pid": 5, "name": "SUGAR", "uom_id": 2, "ppu": 40.0},
    # {"pid": 3, "name": "DAL", "uom_id": 2, "ppu": 120.0},
    # {"pid": 4, "name": "RICE", "uom_id": 2, "ppu": 80.0},
    # {"pid": 8, "name": "OIL", "uom_id": 5, "ppu": 150.0},
    # {"pid": 9, "name": "TEA", "uom_id": 6, "ppu": 200.0},
    # {"pid": 10, "name": "COFFEE", "uom_id": 6, "ppu": 300.0}]
    # for i in products:
    #     insert_product(connection,i)

    get_all_products(connection)

    delete_product(connection, "5")

    get_all_products(connection)