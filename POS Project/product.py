import requests
import pandas as pd 

product_data = requests.get('http://localhost:5000/api/products').json()

df_product = pd.DataFrame(product_data)

print(df_product.isnull().sum())
print(df_product.isnull().sum())
# print(df_product)
print(df_product[df_product['Price'] <= 0])
print(df_product.columns)