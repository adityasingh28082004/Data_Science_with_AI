import pandas as pd
import numpy as np


dataset = pd.read_csv(r"D:\Data_science_with_AI\Libraries\sales_dataset.csv")
# print(dataset)

# print(dataset.shape)
# print(dataset.columns)
# print(dataset.dtypes)
# df = dataset.info()
# print(df)
# df1= dataset.describe()
# print(df1)

# df3= dataset.isnull()
# print(df3)
df4= dataset.isnull().sum()
# print(df4)
df5 = dataset.isnull().sum().sum()
# print(df5)

dataset["total_sale"] = dataset["Quantity"] * dataset ["Unit_Price"]  
# print(dataset[["Order_ID", "Product", "Quantity", "Unit_Price", "total_sale"]])

# print(dataset["total_sale"].sum())
    
arr1= np.nansum(dataset["total_sale"].to_numpy())

# print(arr1)

pds = dataset.groupby('Product')['total_sale'].sum()
# print(pds)

df = pds.sort_values( ascending = False)
# print(df)

best_selling = dataset.groupby('Product')['Quantity'].sum()
# print(best_selling)
sort_best_selling = best_selling.sort_values(ascending = False)
# print(sort_best_selling)
city_sale = dataset.groupby('City')['total_sale'].sum()
# print(city_sale)

sort_by_city= city_sale.sort_values(ascending= False)
# print(sort_by_city)

average = dataset['total_sale'].mean()
# print(average)

minimum = dataset['total_sale'].min()
# print(minimum)
maximum = dataset['total_sale'].max()
# print(maximum)

np_maximum = np.nanmax(dataset['total_sale'].to_numpy())
# print(np_maximum)

np_minimum = np.nanmin(dataset['total_sale'].to_numpy())
# print(np_minimum)

standard_deviation = dataset['total_sale'].std()
# print(standard_deviation)

np_std = np.nanstd(dataset['total_sale'].to_numpy(),ddof= 1)
# print(np_std)

median = dataset['total_sale'].median()
# print(median)

np_median = np.nanmedian(dataset['total_sale'].to_numpy())
# print(np_median)

average = dataset.groupby('Product')['total_sale'].mean()
# print(average)
dup = (dataset.duplicated().sum())
# print(dup)

column_duplicate =  (dataset.duplicated(subset=['Product','Quantity','Unit_Price','Order_Date','City']).sum())
# print(column_duplicate)

cleaned_dataset =  dataset.drop_duplicates(subset=['Product','Quantity','Unit_Price','Order_Date','City'])
# print(cleaned_dataset)

# print(cleaned_dataset.shape)
# print(cleaned_dataset.isnull().sum())

# print(cleaned_dataset['Quantity'].mean())
# print(cleaned_dataset['Quantity'].median())

cleaned_dataset['Quantity'] = cleaned_dataset['Quantity'].fillna(round((cleaned_dataset['Quantity'].median())))
# print(cleaned_dataset['Quantity'])

# print(dataset['Unit_Price'].median())

cleaned_dataset['Unit_Price'] = cleaned_dataset['Unit_Price'].fillna(dataset['Unit_Price'].median())
# print(cleaned_dataset['Unit_Price'])
# print(cleaned_dataset['City'].mode())

cleaned_dataset['City'] = cleaned_dataset['City'].fillna('Bhopal')
# print(cleaned_dataset['City'])

# print(cleaned_dataset.isnull().sum())
cleaned_dataset["total_sale"] = cleaned_dataset["Quantity"] * cleaned_dataset["Unit_Price"]

# print(cleaned_dataset[["Order_ID", "Quantity", "Unit_Price", "total_sale"]])

# print(cleaned_dataset.isnull().sum())
cleaned_dataset['Order_Date'] = pd.to_datetime(cleaned_dataset['Order_Date'])
# print(cleaned_dataset.dtypes)

# print(cleaned_dataset['Order_Date'].dt.year)
# print(cleaned_dataset['Order_Date'].dt.month)
# print(cleaned_dataset['Order_Date'].dt.day)
# print(cleaned_dataset['Order_Date'].dt.day_name())
# print(cleaned_dataset['Order_Date'].dt.month_name())

cleaned_dataset['Day_Name'] = cleaned_dataset['Order_Date'].dt.day_name()
# print(cleaned_dataset[["Order_Date", "Day_Name"]])

revenue = cleaned_dataset.groupby('Day_Name')['total_sale'].sum()
# print(revenue)

# print(revenue.sort_values(ascending = False))

date = cleaned_dataset["Order_Date"].between('2026-01-10' , '2026-01-15')
# print(cleaned_dataset[date])

Filtering = (cleaned_dataset['Category'] == 'Electronics') & (cleaned_dataset ['total_sale'] > 20000)
# print(cleaned_dataset[Filtering])

print(cleaned_dataset.to_csv('cleaned_sales_data.csv'))