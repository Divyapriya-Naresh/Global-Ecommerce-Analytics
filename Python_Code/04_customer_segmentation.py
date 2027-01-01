# PROJECT 17 - CUSTOMER SEGMENTATION (RFM ANALYSIS)

# 1. IMPORT LIBRARIES
import pandas as pd

# 2. LOAD DATASETS
customers = pd.read_csv("../SQL/customers.csv", sep=";")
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

# 6. SET ANALYSIS DATE
analysis_date = pd.Timestamp("2026-12-28")

# 7. CALCULATE RFM VALUES
rfm = sales_data.groupby("Customer_ID").agg(
    Recency=("Order_Date", lambda x: (analysis_date - x.max()).days),
    Frequency=("Order_ID", "count"),
    Monetary=("Payment_Amount", "sum")
).reset_index()

# 8. ADD CUSTOMER NAMES
rfm = pd.merge(
    rfm,
    customers[["Customer_ID", "Customer_Name"]],
    on="Customer_ID",
    how="right"
)

# 9. DISPLAY RFM ANALYSIS
print("\nCUSTOMER RFM ANALYSIS")
print(rfm.to_string(index=False))

# 10. CALCULATE RECENCY SCORE

rfm["Recency_Score"] = 1

rfm.loc[rfm["Recency"] <= 30, "Recency_Score"] = 5
rfm.loc[
    (rfm["Recency"] > 30) & (rfm["Recency"] <= 60),
    "Recency_Score"
] = 4
rfm.loc[
    (rfm["Recency"] > 60) & (rfm["Recency"] <= 90),
    "Recency_Score"
] = 3
rfm.loc[
    (rfm["Recency"] > 90) & (rfm["Recency"] <= 180),
    "Recency_Score"
] = 2

# 11. CALCULATE FREQUENCY SCORE

rfm["Frequency_Score"] = 1

rfm.loc[rfm["Frequency"] >= 2, "Frequency_Score"] = 3
rfm.loc[rfm["Frequency"] >= 3, "Frequency_Score"] = 5

# 12. CALCULATE MONETARY SCORE

rfm["Monetary_Score"] = 1

rfm.loc[rfm["Monetary"] >= 10000, "Monetary_Score"] = 3
rfm.loc[rfm["Monetary"] >= 50000, "Monetary_Score"] = 5

# 13. DISPLAY RFM SCORES

print("\nCUSTOMER RFM SCORES")

print(
    rfm[
        [
            "Customer_ID",
            "Customer_Name",
            "Recency_Score",
            "Frequency_Score",
            "Monetary_Score"
        ]
    ].to_string(index=False)
)

# 14. CALCULATE TOTAL RFM SCORE

rfm["RFM_Total_Score"] = (
    rfm["Recency_Score"] +
    rfm["Frequency_Score"] +
    rfm["Monetary_Score"]
)

# 15. ASSIGN CUSTOMER SEGMENTS

rfm["Customer_Segment"] = "Others"

# Champions
rfm.loc[
    (rfm["Recency_Score"] >= 4) &
    (rfm["Frequency_Score"] >= 3) &
    (rfm["Monetary_Score"] >= 3),
    "Customer_Segment"
] = "Champions"

# Loyal Customers
rfm.loc[
    (rfm["Frequency_Score"] >= 3) &
    (rfm["Customer_Segment"] == "Others"),
    "Customer_Segment"
] = "Loyal Customers"

# At Risk Customers
rfm.loc[
    (rfm["Recency_Score"] <= 2) &
    (rfm["Frequency_Score"] >= 3),
    "Customer_Segment"
] = "At Risk"

# 16. DISPLAY CUSTOMER SEGMENTS

print("\nCUSTOMER SEGMENTATION RESULTS")

print(
    rfm[
        [
            "Customer_Name",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Total_Score",
            "Customer_Segment"
        ]
    ].to_string(index=False)
)

# 17. CUSTOMER SEGMENT COUNT

print("\nCUSTOMER SEGMENT COUNT")

print(rfm["Customer_Segment"].value_counts())

# 18. SORT CUSTOMERS BY RFM SCORE

rfm = rfm.sort_values(
    by="RFM_Total_Score",
    ascending=False
)

# 19. EXPORT RFM ANALYSIS

rfm.to_csv(
    "rfm_customer_segmentation.csv",
    index=False
)

# 20. EXPORT CUSTOMER SEGMENT SUMMARY

segment_summary = rfm.groupby(
    "Customer_Segment"
).agg(
    Total_Customers=("Customer_ID", "count"),
    Total_Revenue=("Monetary", "sum")
).reset_index()

segment_summary.to_csv(
    "customer_segment_summary.csv",
    index=False
)

print("\nRFM ANALYSIS FILES SAVED SUCCESSFULLY!")
print(segment_summary.to_string(index=False))
