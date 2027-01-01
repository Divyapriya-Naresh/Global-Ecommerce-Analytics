
# PROJECT 17 - GLOBAL E-COMMERCE ANALYTICS

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np

# 2. LOAD DATASETS

countries = pd.read_csv("../SQL/countries.csv", sep=";")
customers = pd.read_csv("../SQL/customers.csv", sep=";")
products = pd.read_csv("../SQL/products.csv", sep=";")
orders = pd.read_csv("../SQL/orders.csv", sep=";")
order_items = pd.read_csv("../SQL/order_items.csv", sep=";")
payments = pd.read_csv("../SQL/payments.csv", sep=";")
deliveries = pd.read_csv("../SQL/deliveries.csv", sep=";")
returns = pd.read_csv("../SQL/returns.csv", sep=";")

# 3. DISPLAY DATASET SHAPES (Rows, Columns)

print("COUNTRIES:", countries.shape)
print("CUSTOMERS:", customers.shape)
print("PRODUCTS:", products.shape)
print("ORDERS:", orders.shape)
print("ORDER ITEMS:", order_items.shape)
print("PAYMENTS:", payments.shape)
print("DELIVERIES:", deliveries.shape)
print("RETURNS:", returns.shape)

# 4. CHECK DATA TYPES

print("\nCUSTOMERS DATA TYPES")
print(customers.dtypes)

print("\nORDERS DATA TYPES")
print(orders.dtypes)

# 5. CHECK MISSING VALUES

print("\nMISSING VALUES IN ALL TABLES")

tables = {
    "Countries": countries,
    "Customers": customers,
    "Products": products,
    "Orders": orders,
    "Order_Items": order_items,
    "Payments": payments,
    "Deliveries": deliveries,
    "Returns": returns
}

for name, df in tables.items():
    print("\n", name)
    print(df.isnull().sum())

# 6. CONVERT DATE COLUMNS

customers["Signup_Date"] = pd.to_datetime(customers["Signup_Date"])

orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])

payments["Payment_Date"] = pd.to_datetime(payments["Payment_Date"])

deliveries["Dispatch_Date"] = pd.to_datetime(deliveries["Dispatch_Date"])

deliveries["Delivery_Date"] = pd.to_datetime(deliveries["Delivery_Date"])

returns["Return_Date"] = pd.to_datetime(returns["Return_Date"])


# 7. VERIFY DATE CONVERSION

print("\nDATE COLUMN DATA TYPES")

print(customers["Signup_Date"].dtype)
print(orders["Order_Date"].dtype)
print(payments["Payment_Date"].dtype)
print(deliveries["Dispatch_Date"].dtype)
print(deliveries["Delivery_Date"].dtype)
print(returns["Return_Date"].dtype)

# 8. CHECK DUPLICATE RECORDS

for name, df in tables.items():

    print("\n", name)

    print("Duplicate Rows:", df.duplicated().sum())

# 9. CHECK DUPLICATE PRIMARY KEYS

primary_keys = {
    "Countries": (countries, "Country_ID"),
    "Customers": (customers, "Customer_ID"),
    "Products": (products, "Product_ID"),
    "Orders": (orders, "Order_ID"),
    "Order_Items": (order_items, "Order_Item_ID"),
    "Payments": (payments, "Payment_ID"),
    "Deliveries": (deliveries, "Delivery_ID"),
    "Returns": (returns, "Return_ID")
}

print("\nPRIMARY KEY DUPLICATE CHECK")

for name, (df, column) in primary_keys.items():

    duplicate_count = df[column].duplicated().sum()

    print(name, ":", duplicate_count)

# 10. CHECK INVALID VALUES

print("\nINVALID PRODUCT VALUES")

print("Negative Unit Cost:")
print(products[products["Unit_Cost"] < 0])

print("Selling Price Below Cost:")
print(products[products["Unit_Price"] < products["Unit_Cost"]])


# CHECK ORDER ITEM VALUES

print("\nINVALID ORDER ITEM VALUES")

print("Zero or Negative Quantity:")
print(order_items[order_items["Quantity"] <= 0])

print("Invalid Discount:")
print(order_items[
    (order_items["Discount"] < 0) |
    (order_items["Discount"] > 100)
])

# 11. CHECK FOREIGN KEY REFERENCES

print("\nFOREIGN KEY VALIDATION")

# Orders - Customer ID
invalid_customers = orders[
    ~orders["Customer_ID"].isin(customers["Customer_ID"])
]
print("Invalid Customer References:", len(invalid_customers))


# Orders - Country ID
invalid_countries = orders[
    ~orders["Country_ID"].isin(countries["Country_ID"])
]
print("Invalid Order Country References:", len(invalid_countries))


# Order Items - Order ID
invalid_orders = order_items[
    ~order_items["Order_ID"].isin(orders["Order_ID"])
]
print("Invalid Order References:", len(invalid_orders))


# Order Items - Product ID
invalid_products = order_items[
    ~order_items["Product_ID"].isin(products["Product_ID"])
]
print("Invalid Product References:", len(invalid_products))


# Payments - Order ID
invalid_payment_orders = payments[
    ~payments["Order_ID"].isin(orders["Order_ID"])
]
print("Invalid Payment References:", len(invalid_payment_orders))


# Deliveries - Order ID
invalid_delivery_orders = deliveries[
    ~deliveries["Order_ID"].isin(orders["Order_ID"])
]
print("Invalid Delivery References:", len(invalid_delivery_orders))


# Returns - Order Item ID
invalid_return_items = returns[
    ~returns["Order_Item_ID"].isin(order_items["Order_Item_ID"])
]
print("Invalid Return References:", len(invalid_return_items))

