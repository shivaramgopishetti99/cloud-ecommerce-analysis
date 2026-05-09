import pandas as pd

# Load datasets
orders = pd.read_csv("../data/olist_orders_dataset.csv")
customers = pd.read_csv("../data/olist_customer_dataset.csv")
payments = pd.read_csv("../data/olist_order_payments_dataset.csv")
items = pd.read_csv("../data/olist_order_items_dataset.csv")

# Merge orders and customers
df = orders.merge(customers, on="customer_id", how="left")

# Merge payments
df = df.merge(payments, on="order_id", how="left")

# Merge order items
df = df.merge(items, on="order_id", how="left")

# Save final dashboard dataset
df.to_csv("../data/final_dashboard_data.csv", index=False)

print(df.head())
print("Saved final_dashboard_data.csv")
print("Final Shape:", df.shape)