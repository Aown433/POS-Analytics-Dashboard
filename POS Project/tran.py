import requests
import pandas as pd

tran_data = requests.get('http://localhost:5000/api/transactions').json()

df = pd.DataFrame(tran_data)

print(df.isnull().sum())
print(df.duplicated().sum())

sales = requests.get( 'http://localhost:5000/api/sales-by-store')

df_sale = pd.DataFrame(sales)
print(df_sale)
print(df_sale.isnull().sum())

print(df_sale.duplicated().sum())