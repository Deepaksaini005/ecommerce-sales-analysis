import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv(r"C:\Users\saini\Downloads\archive (1)\data.csv" , encoding='latin-1')

# Exploratory Data Analysis (EDA) 
print(data.head(5))
print(data.info())
print(data.describe())
print(data.dropna(inplace=True))
print(data.isnull().sum())
print(data.nunique())  # shows the number of unique values in each column
print(data.drop_duplicates(inplace=True))  # removes duplicate rows from the dataset
print(data.duplicated().sum())  # shows the number of duplicated rows in the dataset
print(data.shape)  # shows the number of rows and columns in the dataset


# Total  Customers - unique customer IDs
total_customers = data['CustomerID'].nunique()  # counts the number of unique customer IDs
print(f"Total Customers: {total_customers}")

# Total Orders - unique invoice numbers
total_orders = data['InvoiceNo'].nunique()  # counts the number of unique invoice numbers
print(f"Total Orders: {total_orders}")  

data["Revenue"] = data["Quantity"] * data["UnitPrice"]
print(data["Revenue"])



#Data Visualization

# top 5 products by QUANTITY -

top_products =data.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(5)  # ye dega hamko  top 5 products by quantity sold
plt.figure(figsize=(10,6))
sns.barplot(x=top_products.index, y=top_products.values , palette="viridis")
plt.title("Top 5 Products by Quantity")
plt.xlabel("Quantity")
plt.ylabel("Product Description")
plt.xticks(rotation=5) 
plt.savefig("top_products.png")  # saves the plot as an image file
plt.tight_layout()
plt.show()

# top 5 products by REVENUE -
top_revenue = data.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(5)  # ye dega hamko top 10 products by revenue
plt.pie(top_revenue.values, labels=top_revenue.index, autopct='%1.1f%%', startangle=140)
plt.title("Top 5 Products by Revenue")
donut_chart = plt.Circle((0, 0), 0.70, color='white')  # creates a white circle to make the pie chart look like a donut chart
plt.gca().add_artist(donut_chart)  
plt.axis('equal')
plt.legend(top_revenue.index,title="Products", loc="best")
plt.savefig("top_revenue.png")  # saves the plot as an image file
plt.show()

# top 5 customers by REVENUE -
top_customers = data.groupby("CustomerID")["Revenue"].sum().sort_values(ascending=False).head(5)  # ye dega hamko top 5 customers by revenue
plt.figure(figsize=(10,6))
sns.barplot(x=top_customers.index, y=top_customers.values , palette="viridis")
plt.title("Top 5 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Revenue")
plt.savefig("top_customers.png")  # saves the plot as an image file
plt.tight_layout()
plt.show()

# top 5 customers by QUANTITY -
top_customer_quantity = data.groupby("CustomerID")["Quantity"].sum().sort_values(ascending=False).head(5)  # ye dega hamko top 5 customers by quantity
plt.pie(top_customer_quantity.values, labels=top_customer_quantity.index, autopct='%1.1f%%', startangle=120 , explode=[0.1, 0.1, 0.1, 0.1, 0.1])  # explode parameter is used to separate the slices of the pie chart for better visualization
plt.title("Top 5 Customers by Quantity")
plt.legend(top_customer_quantity.index,title="Customer ID", loc="best")
plt.savefig("top_customer_quantity.png")  # saves the plot as an image file
plt.axis('equal')
plt.show()


# top 3 countries by REVENUE -
top_countries = data.groupby("Country")["Revenue"].sum().sort_values(ascending=False ).head(3)  # ye dega hamko top 5 countries by revenue
plt.pie(top_countries.values, labels=top_countries.index, autopct='%1.1f%%', startangle=90 , explode=[0.1, 0.1, 0.1])  # explode parameter is used to separate the slices of the pie chart for better visualization
dono_chart = plt.Circle((0, 0), 0.70, color="#C7D1BE")  # creates a white circle to make the pie chart look like a donut chart
plt.gca().add_artist(dono_chart)
plt.title("Top 3 Countries by Revenue")
plt.legend(top_countries.index,title="Countries",  loc="best" )
plt.savefig("top_countries.png")  # saves the plot as an image file
plt.axis('equal')
plt.show()

# top 3 countries by QUANTITY -
top_countries_quantity = data.groupby("Country")["Quantity"].sum().sort_values(ascending=False).head(3)  # ye dega hamko top 5 countries by quantity
plt.figure(figsize=(10,6))
sns.barplot(x=top_countries_quantity.index, y=top_countries_quantity.values , palette="viridis")
plt.title("Top 3 Countries by Quantity")
plt.xlabel("Country")
plt.ylabel("Quantity")
plt.savefig("top_countries_quantity.png")  # saves the plot as an image file
plt.tight_layout()  
plt.show()


# Profitability Analysis


data["Profit"] = data["Revenue"] * 0.2  # Assuming a profit margin of 20%
top_profit_products = data.groupby("Description")["Profit"].sum().sort_values(ascending=False).head(5)  # ye dega hamko top 5 products by profit
plt.figure(figsize=(10,6))
sns.barplot(x=top_profit_products.index, y=top_profit_products.values , palette="viridis")
plt.title("Top 5 Products by Profit")
plt.xlabel("Product Description")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.savefig("top_profit_products.png")  # saves the plot as an image file
plt.tight_layout()
plt.show()



# # Customer Lifetime Value
# customer_lifetime_value = data.groupby("CustomerID")["Revenue"].sum()  # calculates the total revenue generated by each customer
# plt.figure(figsize=(10,6))
# sns.histplot(customer_lifetime_value, bins=30, kde=True, color  = "blue")  # creates a histogram to visualize the distribution of customer lifetime value
# plt.title("Customer Lifetime Value Distribution")
# plt.xlabel("Customer Lifetime Value")
# plt.ylabel("Frequency")
# plt.tight_layout()
# plt.show()



# relation between quantity ,unit price and revenue

# plt.figure(figsize=(10,6))
# sns.heatmap(data[["Quantity", "UnitPrice", "Revenue"]].corr(), annot=True, cmap="coolwarm")  # creates a heatmap to visualize the correlation between quantity, unit price, and revenue

# # .corr() method is used to calculate the correlation between the specified columns in the dataset `annot=True` parameter is used to display the correlation values on the heatmap.

# plt.title("Correlation between Quantity, Unit Price, and Revenue")
# plt.tight_layout()
# plt.show()


# relationship between quantity and profit at product level
# product_analysis = data.groupby("Description")[["Quantity","Profit"]].sum()
# plt.figure(figsize=(10,6))
# sns.scatterplot(
#     x="Quantity",
#     y="Profit",
#     data=product_analysis
# )
# plt.title("Product-Level Quantity vs Profit")
# plt.show()