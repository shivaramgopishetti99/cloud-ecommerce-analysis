import pandas as pd
import matplotlib.pyplot as plt

payments = pd.read_csv("data/olist_order_payments_dataset.csv")

payment_counts = payments["payment_type"].value_counts()

print(payment_counts)

payment_counts.plot(kind="bar")

plt.title("Payment Method Analysis")
plt.xlabel("Payment Type")
plt.ylabel("Count")
plt.tight_layout()
plt.show()