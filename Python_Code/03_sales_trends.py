# PROJECT 17 - SALES TREND ANALYSIS

# 1. IMPORT LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt

# 2. LOAD DATASETS
orders = pd.read_csv("../SQL/orders.csv", sep=";")
payments = pd.read_csv("../SQL/payments.csv", sep=";")

# 3. CONVERT DATE COLUMN
orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])

# 4. MERGE ORDERS AND PAYMENTS
sales_data = pd.merge(
    orders,
    payments,
    on="Order_ID",
    how="inner"
)

# 5. FILTER SUCCESSFUL PAYMENTS
sales_data = sales_data[
    sales_data["Payment_Status"] == "Successful"
]

# 6. MONTHLY REVENUE ANALYSIS
sales_data["Month"] = sales_data["Order_Date"].dt.to_period("M")

monthly_revenue = sales_data.groupby(
    "Month"
)["Payment_Amount"].sum().reset_index()

monthly_revenue.rename(
    columns={"Payment_Amount": "Total_Revenue"},
    inplace=True
)

print("\nMONTHLY REVENUE ANALYSIS")
print(monthly_revenue.to_string(index=False))

# 7. COUNTRY-WISE REVENUE ANALYSIS

country_revenue = sales_data.groupby(
    "Country_ID"
)["Payment_Amount"].sum().reset_index()

country_revenue.rename(
    columns={"Payment_Amount": "Total_Revenue"},
    inplace=True
)

country_revenue = country_revenue.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCOUNTRY-WISE REVENUE ANALYSIS")
print(country_revenue.to_string(index=False))

# 8. LOAD PRODUCT AND ORDER ITEM DATA

products = pd.read_csv("../SQL/products.csv", sep=";")
order_items = pd.read_csv("../SQL/order_items.csv", sep=";")

# 9. MERGE ORDER ITEMS WITH PRODUCTS

category_sales = pd.merge(
    order_items,
    products[["Product_ID", "Category"]],
    on="Product_ID",
    how="inner"
)

# 10. MERGE WITH SUCCESSFUL ORDERS

category_sales = pd.merge(
    category_sales,
    sales_data[["Order_ID"]],
    on="Order_ID",
    how="inner"
)

# 11. CALCULATE CATEGORY REVENUE

category_sales["Revenue"] = (
    category_sales["Quantity"] *
    category_sales["Unit_Price"] *
    (1 - category_sales["Discount"] / 100)
)

# 12. GROUP CATEGORY REVENUE

category_revenue = category_sales.groupby(
    "Category"
)["Revenue"].sum().reset_index()

category_revenue = category_revenue.sort_values(
    by="Revenue",
    ascending=False
)

print("\nCATEGORY-WISE REVENUE ANALYSIS")
print(category_revenue.to_string(index=False))

# 12. MONTHLY REVENUE TREND CHART

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue["Month"].astype(str),
    monthly_revenue["Total_Revenue"],
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.grid(True)
plt.tight_layout()

plt.show()

# 13. COUNTRY-WISE REVENUE CHART

plt.figure(figsize=(10, 5))

plt.bar(
    country_revenue["Country_ID"].astype(str),
    country_revenue["Total_Revenue"]
)

plt.title("Country-wise Revenue")
plt.xlabel("Country ID")
plt.ylabel("Total Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# 14. CATEGORY-WISE REVENUE CHART

plt.figure(figsize=(8, 5))

plt.bar(
    category_revenue["Category"],
    category_revenue["Revenue"]
)

plt.title("Category-wise Revenue")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")

plt.tight_layout()

plt.show()

# 15. EXPORT SALES ANALYSIS RESULTS

# Save monthly revenue
monthly_revenue.to_csv(
    "monthly_revenue_analysis.csv",
    index=False
)

# Save country-wise revenue
country_revenue.to_csv(
    "country_revenue_analysis.csv",
    index=False
)

# Save category-wise revenue
category_revenue.to_csv(
    "category_revenue_analysis.csv",
    index=False
)

print("\nSALES ANALYSIS FILES SAVED SUCCESSFULLY!")

