# PROJECT 17 - CUSTOMER ANALYSIS

# 1. IMPORT LIBRARIES

import pandas as pd


# 2. LOAD DATASETS

customers = pd.read_csv("../SQL/customers.csv", sep=";")
orders = pd.read_csv("../SQL/orders.csv", sep=";")
payments = pd.read_csv("../SQL/payments.csv", sep=";")


# 3. CONVERT DATE COLUMN

orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])


# 4. MERGE CUSTOMER AND ORDER DATA

customer_orders = pd.merge(
    customers,
    orders,
    on="Customer_ID",
    how="inner"
)

print("\nCUSTOMER ORDER DETAILS")
print(customer_orders.head())


# 5. MERGE PAYMENT DATA

customer_orders = pd.merge(
    customer_orders,
    payments,
    on="Order_ID",
    how="left"
)

print("\nCUSTOMER TRANSACTION DETAILS")
print(customer_orders.head())

# 6. CUSTOMER PURCHASE FREQUENCY

purchase_frequency = customer_orders[
    customer_orders["Payment_Status"] == "Successful"
]

purchase_frequency = purchase_frequency.groupby(
    ["Customer_ID", "Customer_Name"]
)["Order_ID"].count().reset_index()

purchase_frequency.rename(
    columns={"Order_ID": "Total_Orders"},
    inplace=True
)

purchase_frequency = purchase_frequency.sort_values(
    by="Total_Orders",
    ascending=False
)

print("\nCUSTOMER PURCHASE FREQUENCY")
print(purchase_frequency.to_string(index=False))

# 7. CUSTOMER REVENUE ANALYSIS

customer_revenue = customer_orders[
    customer_orders["Payment_Status"] == "Successful"
]

customer_revenue = customer_revenue.groupby(
    ["Customer_ID", "Customer_Name"]
)["Payment_Amount"].sum().reset_index()

customer_revenue.rename(
    columns={"Payment_Amount": "Total_Revenue"},
    inplace=True
)

customer_revenue = customer_revenue.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCUSTOMER REVENUE ANALYSIS")
print(customer_revenue.to_string(index=False))

# 8. CUSTOMER SEGMENTATION

customer_segments = customer_revenue.copy()

customer_segments["Customer_Segment"] = "Low Value"

customer_segments.loc[
    customer_segments["Total_Revenue"] >= 10000,
    "Customer_Segment"
] = "Medium Value"

customer_segments.loc[
    customer_segments["Total_Revenue"] >= 50000,
    "Customer_Segment"
] = "High Value"

print("\nCUSTOMER SEGMENTATION")
print(customer_segments.to_string(index=False))


# 9. CUSTOMER SEGMENT COUNT

print("\nCUSTOMER SEGMENT COUNT")

print(
    customer_segments["Customer_Segment"].value_counts()
)

# 9. IDENTIFY INACTIVE CUSTOMERS

# Select successful orders
successful_orders = customer_orders[
    customer_orders["Payment_Status"] == "Successful"
].copy()

# Find each customer's last successful order date
last_order = successful_orders.groupby(
    ["Customer_ID", "Customer_Name"]
)["Order_Date"].max().reset_index()

# Rename column
last_order.rename(
    columns={"Order_Date": "Last_Order_Date"},
    inplace=True
)

# Include all customers
all_customers = customers[
    ["Customer_ID", "Customer_Name"]
].merge(
    last_order,
    on=["Customer_ID", "Customer_Name"],
    how="left"
)

# Calculate days since last order
analysis_date = pd.Timestamp("2026-12-28")

all_customers["Days_Since_Last_Order"] = (
    analysis_date - all_customers["Last_Order_Date"]
).dt.days

# Identify inactive customers
inactive_customers = all_customers[
    all_customers["Last_Order_Date"].isna() |
    (all_customers["Days_Since_Last_Order"] > 90)
]

print("\nINACTIVE CUSTOMERS")
print(inactive_customers.to_string(index=False))

print("\nTOTAL INACTIVE CUSTOMERS:", len(inactive_customers))

# 10. EXPORT CUSTOMER ANALYSIS RESULTS

# Save purchase frequency
purchase_frequency.to_csv(
    "customer_purchase_frequency.csv",
    index=False
)

# Save customer revenue
customer_revenue.to_csv(
    "customer_revenue_analysis.csv",
    index=False
)

# Save customer segments
customer_segments.to_csv(
    "customer_segmentation.csv",
    index=False
)

# Save inactive customers
inactive_customers.to_csv(
    "inactive_customers.csv",
    index=False
)

print("\nCUSTOMER ANALYSIS FILES SAVED SUCCESSFULLY!")

