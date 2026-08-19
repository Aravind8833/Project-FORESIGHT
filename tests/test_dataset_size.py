import pandas as pd

sales = pd.read_csv(
    "dataset/retail_clean_dataset/sales_transactions.csv"
)

print("Shape:")
print(sales.shape)