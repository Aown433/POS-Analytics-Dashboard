import requests 
import pandas as pd 

store_data = requests.get('http://localhost:5000/api/stores').json()

df_store = pd.DataFrame(store_data)
print(df_store)
print(df_store.isnull().sum())
print(df_store.duplicated().sum())

df_store = df_store.drop_duplicates()
df_store = df_store.fillna("NaN")

print(df_store.shape)
print(df_store.info())