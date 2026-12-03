import matplotlib.pyplot as plt

import numpy as np 
days = [1, 2, 3, 4, 5]
sales = [100, 150, 120, 180, 200]
fig , ax = plt.subplots()
ax.plot(days,sales,color="red",marker="o",linewidth = 2,markersize= 10,linestyle= "--")
ax.set_title("Sales Data")
ax.set_xlabel("Days")
ax.set_ylabel("Sales")
ax.grid(True)
plt.show()


days = [1, 2, 3, 4, 5]
sales = [100, 150, 120, 180, 200]
expenses = [80, 100, 90, 130, 150]


fig, ax = plt.subplots()

ax.plot(days, sales, label = "Sales" )
ax.plot(days, expenses, label = "Expenses")
ax.set_title("Sales and Expenses Data")
ax.set_xlabel("Days")
ax.set_ylabel("Amount")

ax.legend()
plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [10000, 15000, 12000, 20000, 25000, 30000]
fig, ax = plt.subplots()
ax.plot(months, sales , marker = "o")
ax.set_title("Monthly sales Data ")
ax.set_xlabel("Months")
ax.set_ylabel("Sales")
ax.grid(True)

plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May"]

laptop = [100, 120, 150, 140, 180]

mobile = [80, 90, 110, 130, 150]

tablet = [60, 70, 85, 90, 110]

fig, ax = plt.subplots()

ax.plot(months, laptop , label = "Laptop", marker = "o")
ax.plot(months,mobile , label = "Mobile", marker = "o")
ax.plot(months,tablet,label = "Tablet",marker = "o")

ax.set_title("Monthly Sales Data")
ax.set_xlabel("Months")
ax.set_ylabel("Sales")
ax.legend()
ax.grid(True)
plt.show()

products = ["Laptop", "Mobile", "Tablet", "Headphones"]

sales = [55000, 30000, 20000, 10000]

fig , ax = plt.subplots()

ax.bar(products,sales)
ax.set_title("Product Sales Data")
ax.set_xlabel("Products")
ax.set_ylabel("Sales")

plt.show()

products = ["Laptop", "Mobile", "Tablet", "Headphones"]

sales = [55000, 30000, 20000, 10000]

fig , ax = plt.subplots()

ax.barh(products,sales, height = 0.3)
ax.set_title("Product Sales Data")
ax.set_xlabel("Products")
ax.set_ylabel("Sales")

plt.show()


products = ["Laptop", "Mobile", "Tablet"]

sales_2025 = [50000, 30000, 20000]
sales_2026 = [60000, 35000, 25000]

x = np.arange(len(products))

fig, ax = plt.subplots()
width = 0.35

bars1 = ax.bar(x - width/2, sales_2025, width, label="2025")
bars2 = ax.bar(x + width/2, sales_2026, width, label="2026")

ax.bar_label(bars1)
ax.bar_label(bars2)

ax.set_xticks(x)
ax.set_xticklabels(products)

ax.set_title("Product Sales Comparison")
ax.set_xlabel("Products")
ax.set_ylabel("Sales")

ax.legend()
plt.show()

hours = [1, 2, 3, 4, 5, 6]
marks = [35, 40, 50, 55, 70, 85]

fig, ax = plt.subplots()

ax.scatter(hours, marks,color="red", marker="o", alpha=0.5)

ax.set_title("Study Hours vs Exam Marks")
ax.set_xlabel("Study Hours")
ax.set_ylabel("Marks")

plt.show()

boys = [45, 55, 65, 75]
girls = [50, 60, 70, 85]

hours = [1, 2, 3, 4]

fig, ax = plt.subplots()

ax.scatter(hours, boys, color="blue", label="Boys")
ax.scatter(hours, girls, color="red", label="Girls")

ax.legend()
plt.show()

marks = [35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

fig, ax = plt.subplots()

ax.hist(marks,bins=10,color="skyblue", edgecolor="black")

ax.set_title("Students Marks Distribution")
ax.set_xlabel("Marks")
ax.set_ylabel("Number of Students")

plt.show()

spending = [20, 25, 30, 35, 40, 45, 50, 55, 60, 150, 180, 200]

fig, ax = plt.subplots()

ax.hist(spending, bins=5, color="skyblue", edgecolor="black")

ax.set_title("Customer Spending Distribution")
ax.set_xlabel("Spending")
ax.set_ylabel("Frequency")

plt.show()

marks = [35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 200]

fig, ax = plt.subplots()

ax.boxplot(marks)

ax.set_title("Students Marks Distribution")
ax.set_ylabel("Marks")

plt.show()

it_salary = [25000, 30000, 35000, 40000, 45000]
hr_salary = [20000, 25000, 28000, 32000, 35000]

fig, ax = plt.subplots()

ax.boxplot([it_salary, hr_salary])

ax.set_xticks([1, 2])
ax.set_xticklabels(["IT", "HR"])

ax.set_title("Department Salary Comparison")
ax.set_ylabel("Salary")

plt.show()

products = ["Laptop", "Mobile", "Tablet", "Headphones"]
sales = [50000, 30000, 15000, 5000]

plt.style.use("dark_background")



fig, ax = plt.subplots()
colors = ["red", "blue", "green", "orange"]

explode = [0.1, 0, 0, 0]
ax.pie(sales, labels=products,autopct="%1.1f%%", colors = colors,explode=explode,startangle=90)


ax.set_title("Product Sales Distribution")

plt.show()

fig, ax = plt.subplots(1,2, figsize=(10,5))
plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [10000, 15000, 12000, 18000, 25000]

products = ["Laptop", "Mobile", "Tablet"]
product_sales = [50000, 30000, 15000]

fig, ax = plt.subplots(1, 2, figsize=(10, 5))

# First graph
ax[0].plot(months, sales, marker="o")
ax[0].set_title("Monthly Sales")

# Second graph
ax[1].bar(products, product_sales)
ax[1].set_title("Product Sales")

plt.tight_layout()
plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [10000, 15000, 12000, 18000, 25000]

products = ["Laptop", "Mobile", "Tablet"]
product_sales = [50000, 30000, 15000]

fig, ax = plt.subplots(2, 1, figsize=(10, 5))

# First graph
ax[0].plot(months, sales, marker="o")
ax[0].set_title("Monthly Sales")

# Second graph
ax[1].bar(products, product_sales)
ax[1].set_title("Product Sales")

plt.tight_layout()
plt.show()