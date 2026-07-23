from flask import Flask, jsonify, request
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# Database Connection Function
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Raza2092!",
            database="pos_system"
        )
        return conn
    except Error as e:
        return None

# ============================================
# API ENDPOINTS
# ============================================

# 1. GET ALL TRANSACTIONS
@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.callproc('sp_GetAllTransactions')
    
    transactions = []
    for result in cursor.stored_results():
        transactions = result.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(transactions)

# 2. GET SALES BY STORE
@app.route('/api/sales-by-store', methods=['GET'])
def get_sales_by_store():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.callproc('sp_GetSalesByStore')
    
    sales_data = []
    for result in cursor.stored_results():
        sales_data = result.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(sales_data)

# 3. GET PRODUCT PERFORMANCE
@app.route('/api/product-performance', methods=['GET'])
def get_product_performance():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.callproc('sp_GetProductPerformance')
    
    products = []
    for result in cursor.stored_results():
        products = result.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(products)

# 4. GET CUSTOMER SALES
@app.route('/api/customer-sales', methods=['GET'])
def get_customer_sales():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.callproc('sp_GetCustomerSales')
    
    customers = []
    for result in cursor.stored_results():
        customers = result.fetchall()
    
    cursor.close()
    conn.close()
    
    return jsonify(customers)

@app.route('/api/stores', methods=['GET'])
def get_stores():
    conn = get_db_connection()
    if not conn:
        return jsonify({'error' : 'database connection faild'})

    cursor = conn.cursor(dictionary=True)
    query = """
    SELECT * 
    FROM Store 
   JOIN City ON Store.CityID = City.CityID
    """
    cursor.execute(query)
    Stores = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(Stores)



@app.route('/api/products', methods=['GET'])
def get_products():
   conn = get_db_connection()
   if not conn:
       return jsonify({"error" : "database connection failed"})
   cursor = conn.cursor(dictionary=True)
   query = """
SELECT Product.ProductID, Product.ProductName, Product.Price, 
       Product.Cost, Product.StockQty, Category.CategoryName
FROM Product
JOIN Category ON Product.CategoryID = Category.CategoryID

   """
   cursor.execute(query)
   product = cursor.fetchall()
   
   cursor.close()
   conn.close()
   
   return jsonify(product)

# ============================================
# ROOT ENDPOINT (Test ke liye)
# ============================================

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "API is running", "database": "pos_system"})

# ============================================
# RUN KARO
# ============================================

if __name__ == '__main__':
    print(" flask API Starting...")
    print(" Endpoints:")
    print("   - GET /api/health (test)")
    print("   - GET /api/transactions")
    print("   - GET /api/sales-by-store")
    print("   - GET /api/product-performance")
    print("   - GET /api/customer-sales")
    print("   - GET /api/stores")
    print("   - GET /api/products")
    print("\n Running on http://localhost:5000")
    app.run(debug=True, port=5000)