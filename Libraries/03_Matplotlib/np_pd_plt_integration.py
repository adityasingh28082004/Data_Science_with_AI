import numpy as np
import pandas as pd 

import matplotlib.pyplot as plt

# months = np.array(["Jan", "Feb", "Mar", "Apr", "May"])
# sales = np.array([10000, 15000, 12000, 18000, 25000])

# fig, ax = plt.subplots()

# ax.plot(months, sales, marker="o")

# ax.set_title("Monthly Sales")
# ax.set_xlabel("Months")
# ax.set_ylabel("Sales")

# plt.show()



# data = {
#     "Product": ["Laptop", "Mobile", "Tablet", "Headphones"],
#     "Sales": [50000, 30000, 15000, 5000]
# }

# df = pd.DataFrame(data)


# df.plot(x="Product", y="Sales", kind="bar")

# plt.title("Product Sales")
# plt.show()

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Headphones"],
    "Sales_2025": [40000, 25000, 12000, 4000],
    "Sales_2026": [50000, 30000, 15000, 5000]
}

df = pd.DataFrame(data)

df.plot(x="Product", kind="bar", subplots=True, figsize=(8, 6))

plt.tight_layout()
plt.show()