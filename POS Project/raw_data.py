import mysql.connector
from datetime import datetime, timedelta
import random

# Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Raza2092!", 
    database="pos_system"
)

cursor = conn.cursor()

try:
    # 1. INSERT CITIES
    cities_data = [
        ("Lahore", "Punjab", "Lahore is business hub"),
        ("Karachi", "Sindh", "Largest city of Pakistan"),
        ("Islamabad", "ICT", "Capital city"),
        ("Multan", "Punjab", "City of Saints"),
        ("Peshawar", "KP", "Historic city"),
    ]
    
    cursor.executemany(
        "INSERT INTO City (CityName, State, News) VALUES (%s, %s, %s)",
        cities_data
    )
    print("✅ Cities inserted")

    # 2. INSERT DEPARTMENTS
    departments_data = [
        ("Sales", "Sales Department"),
        ("IT", "Information Technology"),
        ("HR", "Human Resources"),
        ("Accounts", "Accounts Department"),
    ]
    
    cursor.executemany(
        "INSERT INTO Department (DepartmentName, Description) VALUES (%s, %s)",
        departments_data
    )
    print("✅ Departments inserted")

    # 3. INSERT STORES
    stores_data = [
        ("Store Lahore", 1, "Main Branch Lahore", "0300-1234567", "Ali Ahmed"),
        ("Store Karachi", 2, "Karachi Branch", "0300-7654321", "Fatima Khan"),
        ("Store Islamabad", 3, "Capital Branch", "0300-5555555", "Hassan Ali"),
    ]
    
    cursor.executemany(
        "INSERT INTO Store (StoreName, CityID, Address, Phone, Manager) VALUES (%s, %s, %s, %s, %s)",
        stores_data
    )
    print("✅ Stores inserted")

    # 4. INSERT EMPLOYEES
    employees_data = []
    for i in range(1, 21):
        dept_id = random.randint(1, 4)
        store_id = random.randint(1, 3)
        salary = random.randint(30000, 80000)
        hire_date = datetime.now() - timedelta(days=random.randint(30, 730))
        
        employees_data.append((
            f"Employee {i}", dept_id, store_id, 
            "Manager" if i % 5 == 0 else "Staff",
            salary, hire_date.date()
        ))
    
    cursor.executemany(
        "INSERT INTO Employee (EmployeeName, DepartmentID, StoreID, Position, Salary, HireDate) VALUES (%s, %s, %s, %s, %s, %s)",
        employees_data
    )
    print("✅ Employees inserted")

    # 5. INSERT CATEGORIES
    categories_data = [
        ("Electronics", "Electronic devices"),
        ("Clothing", "Apparel and wear"),
        ("Groceries", "Food items"),
        ("Home", "Home appliances"),
    ]
    
    cursor.executemany(
        "INSERT INTO Category (CategoryName, Description) VALUES (%s, %s)",
        categories_data
    )
    print("✅ Categories inserted")

    # 6. INSERT PRODUCTS
    products_data = [
        ("Mobile Phone", 1, 45000, 25000, 50),
        ("Laptop", 1, 120000, 70000, 30),
        ("Shirt", 2, 2500, 1000, 200),
        ("Pants", 2, 3500, 1500, 150),
        ("Rice", 3, 150, 80, 500),
        ("Milk", 3, 200, 100, 300),
        ("Fan", 4, 4500, 2000, 40),
        ("Bulb", 4, 300, 100, 1000),
        ("Shoes", 2, 5000, 2000, 80),
        ("Cheese", 3, 600, 300, 100),
    ]
    
    cursor.executemany(
        "INSERT INTO Product (ProductName, CategoryID, Price, Cost, StockQty) VALUES (%s, %s, %s, %s, %s)",
        products_data
    )
    print("✅ Products inserted")

    # 7. INSERT SUPPLIERS
    suppliers_data = [
        ("Supplier A", 1, "0300-1111111", "supplier_a@email.com"),
        ("Supplier B", 2, "0300-2222222", "supplier_b@email.com"),
        ("Supplier C", 3, "0300-3333333", "supplier_c@email.com"),
    ]
    
    cursor.executemany(
        "INSERT INTO Supplier (SupplierName, CityID, Phone, Email) VALUES (%s, %s, %s, %s)",
        suppliers_data
    )
    print("✅ Suppliers inserted")

    # 8. INSERT CUSTOMERS
    customers_data = []
    for i in range(1, 51):
        city_id = random.randint(1, 5)
        loyalty = random.randint(0, 500)
        customers_data.append((
            f"Customer {i}",
            f"030012345{i:02d}",
            f"customer{i}@email.com",
            city_id,
            loyalty
        ))
    
    cursor.executemany(
        "INSERT INTO Customer (CustomerName, Phone, Email, CityID, LoyaltyPoints) VALUES (%s, %s, %s, %s, %s)",
        customers_data
    )
    print("✅ Customers inserted")

    # 9. INSERT INVENTORY
    for product_id in range(1, 11):
        for store_id in range(1, 4):
            qty = random.randint(10, 100)
            cursor.execute(
                "INSERT INTO Inventory (ProductID, StoreID, Quantity, LastRestockDate) VALUES (%s, %s, %s, %s)",
                (product_id, store_id, qty, datetime.now().date())
            )
    print("✅ Inventory inserted")

    # 10. INSERT PAYMENT METHODS
    payment_data = [
        ("Cash", "Cash Payment"),
        ("Card", "Credit/Debit Card"),
        ("Mobile", "Mobile Money"),
    ]
    
    cursor.executemany(
        "INSERT INTO Payment (PaymentMethod, Description) VALUES (%s, %s)",
        payment_data
    )
    print("✅ Payment methods inserted")

    # 11. INSERT TRANSACTIONS (200 transactions)
    for i in range(1, 201):
        store_id = random.randint(1, 3)
        customer_id = random.randint(1, 50)
        employee_id = random.randint(1, 20)
        payment_id = random.randint(1, 3)
        
        total = random.randint(5000, 50000)
        discount = random.randint(0, int(total * 0.1))
        tax = int((total - discount) * 0.17)
        net = total - discount + tax
        
        trans_date = datetime.now() - timedelta(days=random.randint(0, 90))
        
        cursor.execute(
            "INSERT INTO Transaction (StoreID, CustomerID, EmployeeID, PaymentID, TransactionDate, TotalAmount, DiscountAmount, TaxAmount, NetAmount) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
            (store_id, customer_id, employee_id, payment_id, trans_date, total, discount, tax, net)
        )
    
    print("✅ Transactions inserted")

    # 12. INSERT TRANSACTION ITEMS
    for trans_id in range(1, 201):
        num_items = random.randint(1, 5)
        for _ in range(num_items):
            product_id = random.randint(1, 10)
            qty = random.randint(1, 10)
            
            # Get product price
            cursor.execute("SELECT Price FROM Product WHERE ProductID = %s", (product_id,))
            price = cursor.fetchone()[0]
            line_total = qty * price
            
            cursor.execute(
                "INSERT INTO TransactionItem (TransactionID, ProductID, Quantity, UnitPrice, LineTotal) VALUES (%s, %s, %s, %s, %s)",
                (trans_id, product_id, qty, price, line_total)
            )
    
    print("✅ Transaction Items inserted")

    # Commit all changes
    conn.commit()
    print("\n🎉 ALL DATA INSERTED SUCCESSFULLY!")
    print("Database ready for API and Power BI!")

except Exception as e:
    conn.rollback()
    print(f"❌ Error: {e}")

finally:
    cursor.close()
    conn.close()