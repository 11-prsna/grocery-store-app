from flask import jsonify
from my_sql_connector import db_connection
from tabulate import tabulate
def get_uoms(connection):
    cursor = connection.cursor()

    query = """
    SELECT UOM_ID, UOM_NAME FROM UOM;
    """
    cursor.execute(query)

    results = cursor.fetchall()

    uoms = []
    for r in results:
        uoms.append({
            "id": r[0],
            "name": r[1]
        })

    headers = ["UOM_ID", "UOM_NAME"]
    print(tabulate(results, headers=headers, tablefmt="grid"))  

    return jsonify(uoms)  

if __name__ == "__main__":
    connection = db_connection()
    get_uoms(connection)