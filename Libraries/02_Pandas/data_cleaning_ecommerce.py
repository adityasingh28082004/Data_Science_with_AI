import numpy as np 
import pandas as pd

df = pd.read_csv(r"D:\Data_science_with_AI\Libraries\02_Pandas\ecommerce.csv")
# print(df)

# print(df.shape)
# print(df.columns)

# print(df.info())

# print(df.describe())

null = df.isnull().sum()
# print(null)

dup = df.duplicated(subset = ['Order_ID', 'Date', 'Customer', 'City', 'Category', 
                     'Product', 'Quantity', 'Price', 'Discount', 'Payment', 'Rating'])

# print(dup)

df['Total_sale'] = df['Quantity']*df['Price']
# print(df['Total_sale'] )

total = df['Total_sale'].sum()
# print(total)
# print(df.dtypes)
arr = df.to_numpy()

# print(arr)

# print(arr.dtype)

# print(arr.ndim)
# print(arr.shape)

# print(arr[:5])
# print(arr[-5:])

print(arr[7])


