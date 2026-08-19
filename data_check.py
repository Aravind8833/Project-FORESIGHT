import pandas as pd

files = {
    "sales": "dataset/retail_clean_dataset/sales_transactions.csv",
    "inventory": "dataset/retail_clean_dataset/inventory_snapshot.csv",
    "sku": "dataset/retail_clean_dataset/sku_master.csv",
    "customer": "dataset/retail_clean_dataset/customer_master.csv",
    "store": "dataset/retail_clean_dataset/store_master.csv",
    "promotions": "dataset/retail_clean_dataset/promotions.csv",
    "flags": "dataset/retail_clean_dataset/sku_inventory_flags.csv"
}

for name, path in files.items():
    print("\n" + "="*60)
    print(f"{name.upper()} DATASET")
    print("="*60)

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 Rows:")
    print(df.head())