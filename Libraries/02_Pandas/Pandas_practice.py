import pandas as pd


numbers = pd.Series([100,200,300,400,500])

# print(numbers)

marks =pd.Series ([50000,60000,70000], index=['python','sql','pandas'])
# print(marks)
# print(marks['sql'])

data = {
    "Name": ["Aditya", "Rahul", "Amit"],
    "Age": [25, 28, 30],
    "City": ["Satna", "Bhopal", "Indore"]
}

df = pd.DataFrame(data)
# print(df)

data = [
    ["Laptop", 60000],
    ["Mobile", 25000],
    ["Tablet", 30000]
]

df = pd.DataFrame(data,columns=['Product','Price'])

# print(df)
# print(df.shape)
# print(df.columns)
# print(df.dtypes)

# print(df[['Price']])
# print(df[['Price','Product']])

# print(df.head(2))
# print(df.tail(2))

# print(df.info())
# print (df.describe())

data = {"Department": ["IT", "HR", "IT", "Sales", "HR", "IT"]}

df = pd.DataFrame(data)

# print(df['Department'].value_counts())



data ={'city':['Satna',' Bhopal', 'Satna', 'Indore', 'Bhopal','Satna']}

df = pd.DataFrame(data)
df['city'] = df['city'].str.strip()
# print(df['city'].value_counts())

data = {
"Name" : ["Aditya", "Rahul", None, "Amit"],
"Age": [25, None, 30, 28]
}
df = pd.DataFrame(data)

# print(df.isnull())

# print(df.notnull())
# new_df = df.dropna()
# print(new_df)
df["Age"] = df["Age"].fillna(0)
df["Name"] = df["Name"].fillna("Unknown")

# print(df)

data = {
    "Name": ["Aditya", "Rahul", "Aditya", "Amit"],
    "Age": [25, 30, 25, 28]
}

df = pd.DataFrame(data)
# print(df.duplicated().sum())

# print(df.drop_duplicates())

df = df.rename(columns={
    "Name" : "Emoplyee",
    "Age"  : "Experience"
})

# print(df)

data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Price": ["60000", "25000", "30000"]
}
df = pd.DataFrame(data)
# print(df.dtypes)
# df =  df['Price'].astype(int)
# print(df.dtypes)

data = {"Result" :["Pass", "Fail", "P", "Pass", "P"]}

df = pd.DataFrame(data)

df["Result"] = df["Result"].replace("P","Pass")
# print(df)
data = {
    "Department": ["IT", "HR", "IT", "HR", "Sales"],
    "Salary": [40000, 30000, 50000, 35000, 45000]
}

df = pd.DataFrame(data)

# df = df.groupby("Department")["Salary"].mean()
df = df.groupby("Department")["Salary"].agg(['sum','mean'])
# print(df)

data = {
    "Department": ["IT", "HR", "IT", "HR", "Sales"],
    "Salary": [40000, 30000, 50000, 35000, 45000]
}

df = pd.DataFrame(data)
# df = df.sort_values(by='Salary', ascending = False)

# print(df)

sorted_df = df.sort_values(
    by=["Department", "Salary"],
    ascending=[True, False]
)

# print(sorted_df)
# df=df["Department"].value_counts(ascending=True)
# print(df)
df= df["Department"].value_counts(normalize=True)
# print(df)

data = {
    "Department": ["IT", "HR", None, "IT", "HR", None]
}

df = pd.DataFrame(data)

# print(df["Department"].value_counts(dropna=False))

data = {
    "Name": ["Aditya", "Rahul", "Amit"],
    "Salary": [25000, 35000, 45000]
}

df = pd.DataFrame(data)

# df["Salary"] = df["Salary"].apply(lambda x: x + 10000)

# print(df)
# df["Category"] = df["Salary"].apply(
#     lambda x: "High" if x >= 45000 else "Low"
# )

# print(df)

# df["Annual_Salary"] = df.apply(
#     lambda row: row["Salary"] * 12,
#     axis=1
# )

# print(df)

# df["Department"] = ["IT", "HR", "Sales"]

# df["Department"] = df["Department"].map({
#     "IT": "Information Technology",
#     "HR": "Human Resources",
#     "Sales": "Sales Department"
# })

# print(df)

# df["Salary"] = df["Salary"].map(lambda x: x + 5000)

# print(df)

employees = {
    "Emp_ID": [1, 2, 3, 4],
    "Name": ["Aditya", "Rahul", "Amit", "Priya"]
}

departments = {
    "Emp_ID": [1, 2, 3, 5],
    "Department": ["IT", "HR", "Sales", "Finance"]
}

df1 = pd.DataFrame(employees)
df2 = pd.DataFrame(departments)

result = pd.merge(df1,df2, on = "Emp_ID", how= "inner")
# print(result)

result = pd.merge(df1,df2, on = "Emp_ID", how= "left")
# print(result)

result = pd.merge(df1,df2, on = "Emp_ID", how= "right")
# print(result)
result = pd.merge(df1,df2, on = "Emp_ID", how= "outer")
# print(result)

df1 = pd.DataFrame({
    "Name": ["Aditya", "Rahul"],
    "Salary": [35000, 45000]
})

df2 = pd.DataFrame({
    "Name": ["Amit", "Priya"],
    "Salary": [55000, 40000]
})

result = pd.concat([df1, df2], axis=0)

# print(result)

df1 = pd.DataFrame({
    "Name": ["Aditya", "Rahul"],
    "Salary": [35000, 45000]
})

df2 = pd.DataFrame({
    "Name": ["Amit", "Priya"],
    "Salary": [55000, 40000]
})

result = pd.concat([df1, df2], axis=0)

# print(result)

df1 = pd.DataFrame({
    "Name": ["Aditya", "Rahul"],
    "Salary": [35000, 45000]
})

df2 = pd.DataFrame({
    "Name": ["Amit", "Priya"],
    "Salary": [55000, 40000]
})

result = pd.concat([df1, df2], axis=0 , ignore_index = True)

# print(result)


df1 = pd.DataFrame({
    "Name": ["Aditya", "Rahul", "Amit"]
})

df2 = pd.DataFrame({
    "Salary": [35000, 45000, 55000]
})

result = pd.concat([df1, df2], axis=1)

# print(result)

data = {
    "Name": ["Aditya", "Rahul", "Amit"],
    "Joining_Date": ["2024-01-15", "2023-06-20", "2025-03-10"]
}

df = pd.DataFrame(data)

df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])

# print(df)
# print(df.dtypes)
# df["Year"] = df["Joining_Date"].dt.year
# df["Month"] = df["Joining_Date"].dt.month
# df["Day"] = df["Joining_Date"].dt.day

# # print(df)

# df["Day_Name"] = df["Joining_Date"].dt.day_name()
# df["Month_Name"] = df["Joining_Date"].dt.month_name()

# print(df)
result = df[df["Joining_Date"] > "2024-01-01"]

# print(result)

df = df.sort_values(by="Joining_Date", ascending=True)

# print(df)

# date1 = pd.to_datetime("2024-01-15")
# date2 = pd.to_datetime("2024-02-15")

# difference = date2 - date1

# # print(difference.days)

# dates = pd.date_range(start="2024-01-01", end="2024-01-05")

# # print(dates)

# df = pd.read_csv("employees.csv")
# print(df)

# df = pd.read_csv(r"D:\Data_science_with_AI\Libraries\02_Pandas\employees.csv")
# print(df)

# df.to_csv("new_employees.csv", index=False)

# print(df)
# df2 = pd.read_csv("new_employees.csv")

# print(df2)

# df = pd.read_csv("employees.csv")
# print(df)

# df.to_csv("updated_employees.csv", index = False)
# print(df)

# df = pd.read_excel("employees.xlsx")
# print(df)

# df.to_excel("new_employees.xlsx", index = False)
# print(df)

# df = pd.read_excel("new_employees.xlsx")
# print(df)

data = {
    "Name": ["Aditya", "Rahul", "Amit", "Priya"],
    "Department": ["IT", "HR", "Sales", "IT"],
    "Salary": [35000, 45000, 55000, 40000]
}

df = pd.DataFrame(data)

# df = (df[['Department','Salary']])
# print(df)

# df = (df.iloc[2])
# print(df)

# df = (df.iloc[1:3])

# print(df)

# print(df.iloc[2,2])

# print(df.iloc[0:5,[0,2]])

# print(df.loc[1])

# print(df.loc[1:2])

# print(df.loc[0:4,['Name','Department']])

# result = df[df["Salary"]< 45000]

# print(result)

# result = df[(df["Department"] == "IT")& (df["Salary"]<40000)]
# print(result)

# result= df[(df["Department"]== "HR")|(df["Salary"] < 40000)]

# print(result)

# result = df[((df["Department"]== "IT")|
#             (df["Department"] == "HR"))&
#             (df["Salary" ]> 35000)
#          ]
# # print(result)

# result = df[df["Department"].isin(["HR","Sales"])]
# print(result)

result = df[df["Salary"].between(40000,55000)]
# print(result)

df = pd.read_csv(r'D:\Data_science_with_AI\Libraries\02_Pandas\quantative.csv')
# print(df)

df1 = df.to_excel("quantative.xlsx",index = False)
print(df1)