# PROJECT 17 - RETURNS AND DELIVERY ANALYSIS

# 1. IMPORT LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt

# 2. LOAD DATASETS
orders = pd.read_csv("../SQL/orders.csv", sep=";")
order_items = pd.read_csv("../SQL/order_items.csv", sep=";")
products = pd.read_csv("../SQL/products.csv", sep=";")
returns = pd.read_csv("../SQL/returns.csv", sep=";")
deliveries = pd.read_csv("../SQL/deliveries.csv", sep=";")

# 3. DISPLAY DATASET SHAPES
print("\nDATASET SHAPES")

print("Orders:", orders.shape)
print("Order Items:", order_items.shape)
print("Products:", products.shape)
print("Returns:", returns.shape)
print("Deliveries:", deliveries.shape)

# 4. CONVERT DATE COLUMNS
deliveries["Dispatch_Date"] = pd.to_datetime(
    deliveries["Dispatch_Date"]
)

deliveries["Delivery_Date"] = pd.to_datetime(
    deliveries["Delivery_Date"]
)

returns["Return_Date"] = pd.to_datetime(
    returns["Return_Date"]
)

print("\nDATASETS LOADED SUCCESSFULLY!")

# 5. RETURN REASON ANALYSIS

return_reasons = returns.groupby(
    "Return_Reason"
)["Return_ID"].count().reset_index()

return_reasons = return_reasons.rename(
    columns={"Return_ID": "Total_Returns"}
)

return_reasons = return_reasons.sort_values(
    by="Total_Returns",
    ascending=False
)

print("\nRETURN REASON ANALYSIS")
print(return_reasons.to_string(index=False))

# 6. TOTAL RETURNS

print("\nTOTAL RETURN RECORDS:", len(returns))
print("TOTAL RETURN QUANTITY:", returns["Return_Quantity"].sum())
print("TOTAL REFUND AMOUNT:", returns["Refund_Amount"].sum())

# 7. MERGE RETURNS WITH ORDER ITEMS

return_details = pd.merge(
    returns,
    order_items,
    on="Order_Item_ID",
    how="inner"
)

# 8. MERGE WITH PRODUCTS

return_details = pd.merge(
    return_details,
    products[["Product_ID", "Product_Name", "Category"]],
    on="Product_ID",
    how="inner"
)

# 9. PRODUCT-WISE RETURN ANALYSIS

product_returns = return_details.groupby(
    ["Product_Name", "Category"]
).agg(
    Total_Returns=("Return_Quantity", "sum"),
    Total_Refund=("Refund_Amount", "sum")
).reset_index()

product_returns = product_returns.sort_values(
    by="Total_Returns",
    ascending=False
)

print("\nPRODUCT-WISE RETURN ANALYSIS")
print(product_returns.to_string(index=False))

# 10. DELIVERY STATUS ANALYSIS

delivery_status = deliveries.groupby(
    "Delivery_Status"
)["Delivery_ID"].count().reset_index()

delivery_status = delivery_status.rename(
    columns={"Delivery_ID": "Total_Deliveries"}
)

print("\nDELIVERY STATUS ANALYSIS")
print(delivery_status.to_string(index=False))

# 11. TOTAL DELIVERY COUNT

print("\nTOTAL DELIVERIES:", len(deliveries))

# 12. CALCULATE DELIVERY DAYS

deliveries["Delivery_Days"] = (
    deliveries["Delivery_Date"] - deliveries["Dispatch_Date"]
).dt.days

# 13. AVERAGE DELIVERY TIME

completed_deliveries = deliveries[
    deliveries["Delivery_Days"].notna()
]

average_delivery_days = completed_deliveries["Delivery_Days"].mean()

print("\nDELIVERY TIME ANALYSIS")
print("Completed Deliveries:", len(completed_deliveries))
print("Average Delivery Days:", round(average_delivery_days, 2))

# 14. DELIVERY TIME BY STATUS

delivery_time = completed_deliveries.groupby(
    "Delivery_Status"
)["Delivery_Days"].mean().reset_index()

print("\nAVERAGE DELIVERY DAYS BY STATUS")
print(delivery_time.to_string(index=False))

# 15. COUNTRY-WISE DELIVERY ANALYSIS

country_delivery = deliveries.groupby(
    "Delivery_Country"
).agg(
    Total_Deliveries=("Delivery_ID", "count"),
    Average_Delivery_Days=("Delivery_Days", "mean")
).reset_index()

country_delivery["Average_Delivery_Days"] = country_delivery[
    "Average_Delivery_Days"
].round(2)

country_delivery = country_delivery.sort_values(
    by="Total_Deliveries",
    ascending=False
)

print("\nCOUNTRY-WISE DELIVERY ANALYSIS")
print(country_delivery.to_string(index=False))

# 16. EXPORT RETURN AND DELIVERY ANALYSIS

return_reasons.to_csv(
    "return_reason_analysis.csv",
    index=False
)

product_returns.to_csv(
    "product_return_analysis.csv",
    index=False
)

delivery_status.to_csv(
    "delivery_status_analysis.csv",
    index=False
)

delivery_time.to_csv(
    "delivery_time_analysis.csv",
    index=False
)

country_delivery.to_csv(
    "country_delivery_analysis.csv",
    index=False
)

print("\nALL ANALYSIS FILES EXPORTED SUCCESSFULLY!")

# 17. RETURN REASONS BAR CHART

plt.figure(figsize=(9, 5))

plt.bar(
    return_reasons["Return_Reason"],
    return_reasons["Total_Returns"]
)

plt.title("Return Reasons Analysis")
plt.xlabel("Return Reason")
plt.ylabel("Number of Returns")

plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig("return_reasons_chart.png")

plt.show()

# 18. PRODUCT-WISE RETURNS BAR CHART

plt.figure(figsize=(10, 6))

plt.bar(
    product_returns["Product_Name"],
    product_returns["Total_Returns"]
)

plt.title("Product-wise Return Analysis")
plt.xlabel("Product Name")
plt.ylabel("Returned Quantity")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("product_returns_chart.png")

plt.show()

# 19. DELIVERY STATUS PIE CHART

plt.figure(figsize=(7, 7))

plt.pie(
    delivery_status["Total_Deliveries"],
    labels=delivery_status["Delivery_Status"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Delivery Status Distribution")

plt.tight_layout()

plt.savefig("delivery_status_chart.png")

plt.show()

# 20. COUNTRY-WISE AVERAGE DELIVERY DAYS CHART

plt.figure(figsize=(10, 6))

plt.bar(
    country_delivery["Delivery_Country"],
    country_delivery["Average_Delivery_Days"]
)

plt.title("Average Delivery Days by Country")
plt.xlabel("Country")
plt.ylabel("Average Delivery Days")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("country_delivery_chart.png")

plt.show()



