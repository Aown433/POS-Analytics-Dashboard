import requests
import pandas as pd

BASE_URL = 'http://localhost:5000/api'

# ===== 1. FETCH =====
stores = requests.get(f'{BASE_URL}/stores').json()
products = requests.get(f'{BASE_URL}/products').json()
transactions = requests.get(f'{BASE_URL}/transactions').json()
sales_by_store = requests.get(f'{BASE_URL}/sales-by-store').json()
product_performance = requests.get(f'{BASE_URL}/product-performance').json()
customer_sales = requests.get(f'{BASE_URL}/customer-sales').json()

# ===== 2. DATAFRAME + CLEAN =====
df_stores = pd.DataFrame(stores).drop_duplicates().dropna()
df_products = pd.DataFrame(products).drop_duplicates().dropna()
df_transactions = pd.DataFrame(transactions).drop_duplicates().dropna()
df_sales_by_store = pd.DataFrame(sales_by_store).drop_duplicates().dropna()
df_product_performance = pd.DataFrame(product_performance).drop_duplicates().dropna()
df_customer_sales = pd.DataFrame(customer_sales).drop_duplicates().dropna()

# Date column ko sahi type mein convert karo (agar hai to)
# df_transactions['TransactionDate'] = pd.to_datetime(df_transactions['TransactionDate'])

# ===== 3. EXPORT TO EXCEL (Multi-Sheet) =====
with pd.ExcelWriter('POS_Report.xlsx', engine='openpyxl') as writer:
    df_stores.to_excel(writer, sheet_name='Stores', index=False)
    df_products.to_excel(writer, sheet_name='Products', index=False)
    df_transactions.to_excel(writer, sheet_name='Transactions', index=False)
    df_sales_by_store.to_excel(writer, sheet_name='Sales by Store', index=False)
    df_product_performance.to_excel(writer, sheet_name='Product Performance', index=False)
    df_customer_sales.to_excel(writer, sheet_name='Customer Sales', index=False)

print("✅ Excel file created: POS_Report.xlsx")
print(f"Stores: {df_stores.shape}")
print(f"Products: {df_products.shape}")
print(f"Transactions: {df_transactions.shape}")
print(f"Sales by Store: {df_sales_by_store.shape}")
print(f"Product Performance: {df_product_performance.shape}")
print(f"Customer Sales: {df_customer_sales.shape}")