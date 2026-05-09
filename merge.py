import pandas as pd

orders = pd.read_csv("data/olist_orders_dataset.csv")
customers = pd.read_csv("data/olist_customers_dataset.csv")

df = orders.merge(customers, on="customer_id")

print(df.head())
print("Merged Shape:", df.shape)

df.to_csv("data/merged_data.csv", index=False)
print("Saved merged_data.csv")