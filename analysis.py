import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/merged_data.csv")

status_counts = df["order_status"].value_counts()

print(status_counts)

status_counts.plot(kind="bar")

plt.title("Order Status Analysis")
plt.xlabel("Status")
plt.ylabel("Count")
plt.tight_layout()
plt.show()