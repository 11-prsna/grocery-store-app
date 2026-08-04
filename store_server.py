from my_sql_connector import db_connection
from flask import Flask, render_template, request, jsonify
import dao_products_dao
import dao_uom_dao
import dao_order_details_dao    

app = Flask(__name__)
@app.route("/")
def home():
    return "Welcome to Grocerystore management system!"

@app.route("/get_all_products",methods = ["GET"])
def getallproducts():
    connection = db_connection()
    return dao_products_dao.get_all_products(connection)

@app.route("/insert_products",methods = ["POST"])
def insertproduct():
    connection = db_connection()
    product = request.get_json()
    return dao_products_dao.insert_product(connection,product)

@app.route("/delete_product",methods = ["POST"])
def deleteproduct():
    connection = db_connection()
    product_id = request.get_json()
    return dao_products_dao.delete_product(connection,product_id["pid"])

@app.route("/get_all_uoms",methods = ["GET"])
def getalluoms():
    connection = db_connection()
    return dao_uom_dao.get_uoms(connection)

@app.route("/get_all_orders",methods = ["GET"])
def getallorders():
    connection = db_connection()
    return dao_order_details_dao.get_order_details(connection)

@app.route("/insert_order",methods = ["POST"])
def insertorder():
    connection = db_connection()
    order = request.get_json()
    return dao_order_details_dao.insert_order_details(connection,order) 

@app.route("/delete_order",methods = ["POST"])
def deleteorder():
    connection = db_connection()
    order_id = request.get_json()
    return dao_order_details_dao.delete_order_details(connection,order_id["order_id"])

@app.route("/add_customer", methods=["POST"])
def add_customer():
    connection = db_connection()
    data = request.get_json()
    return dao_customer_dao.insert_customer(connection, data)


@app.route("/get_customers", methods=["GET"])
def get_customers():
    connection = db_connection()
    return dao_customer_dao.get_customers(connection)

@app.route("/products_page")
def products_page():
    return render_template("products.html")

@app.route("/order_page")
def order_page():
    return render_template("order.html")

@app.route("/place_order", methods=["POST"])
def place_order():
    connection = db_connection()
    data = request.get_json()

    # 1. insert order
    order_id = dao_orders_dao.insert_order(connection, data["order"])

    # 2. insert order items
    for item in data["items"]:
        item["order_id"] = order_id
        dao_order_details_dao.insert_order_details(connection, item)

    return {"status": "Order placed successfully"}

if __name__ == "__main__":
    app.run(debug=True)
