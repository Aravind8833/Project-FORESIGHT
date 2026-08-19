import os
import pandas as pd


DATA_DIR = "dataset/retail_clean_dataset"


FILES = [
    "sales_transactions.csv",
    "inventory_snapshot.csv",
    "sku_master.csv",
    "customer_master.csv",
    "promotions.csv",
    "sku_inventory_flags.csv",
    "store_master.csv",
]


def audit_file(filename):

    path = os.path.join(
        DATA_DIR,
        filename
    )

    print("\n" + "=" * 70)
    print(f"FILE: {filename}")
    print("=" * 70)

    if not os.path.exists(path):

        print("STATUS: FILE NOT FOUND")
        return

    # ==================================================
    # SALES TRANSACTIONS
    # ==================================================

    if filename == "sales_transactions.csv":

        total_rows = 0
        exact_duplicate_rows = 0
        duplicate_sku_day_rows = 0
        total_quantity = 0

        usecols = [
            "date",
            "sku_id",
            "quantity",
        ]

        for chunk in pd.read_csv(
            path,
            usecols=usecols,
            chunksize=500_000,
        ):

            total_rows += len(chunk)

            # Exact duplicate rows
            exact_duplicate_rows += (
                chunk.duplicated()
                .sum()
            )

            # Duplicate date + SKU combinations
            duplicate_sku_day_rows += (
                chunk.duplicated(
                    subset=[
                        "date",
                        "sku_id",
                    ]
                )
                .sum()
            )

            total_quantity += (
                chunk["quantity"]
                .sum()
            )

        print(
            f"Rows: {total_rows:,}"
        )

        print(
            f"Exact duplicate rows: "
            f"{exact_duplicate_rows:,}"
        )

        print(
            f"Duplicate date + SKU rows: "
            f"{duplicate_sku_day_rows:,}"
        )

        print(
            f"Total quantity: "
            f"{total_quantity:,.0f}"
        )

        return

    # ==================================================
    # OTHER FILES
    # ==================================================

    df = pd.read_csv(path)

    print(
        f"Rows: {len(df):,}"
    )

    print(
        f"Columns: {len(df.columns):,}"
    )

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isna().sum())

    print(
        f"\nDuplicate rows: "
        f"{df.duplicated().sum():,}"
    )

    # ----------------------------
    # Date validation
    # ----------------------------

    if "date" in df.columns:

        dates = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        print("\nDate range:")
        print(
            f"Start: {dates.min()}"
        )

        print(
            f"End:   {dates.max()}"
        )

        print(
            f"Invalid dates: "
            f"{dates.isna().sum():,}"
        )

    # ----------------------------
    # Inventory date validation
    # ----------------------------

    if "last_restock_date" in df.columns:

        dates = pd.to_datetime(
            df["last_restock_date"],
            errors="coerce"
        )

        print(
            "Invalid last_restock_date values: "
            f"{dates.isna().sum():,}"
        )

    # ----------------------------
    # Promotion date validation
    # ----------------------------

    if "start_date" in df.columns:

        start_dates = pd.to_datetime(
            df["start_date"],
            errors="coerce"
        )

        print(
            "Invalid start_date values: "
            f"{start_dates.isna().sum():,}"
        )

    if "end_date" in df.columns:

        end_dates = pd.to_datetime(
            df["end_date"],
            errors="coerce"
        )

        print(
            "Invalid end_date values: "
            f"{end_dates.isna().sum():,}"
        )


# ==================================================
# RUN AUDIT
# ==================================================

print(
    "\nPROJECT FORESIGHT — DATA QUALITY AUDIT"
)

for filename in FILES:
    audit_file(filename)

print(
    "\n" + "=" * 70
)

print(
    "AUDIT COMPLETE"
)

print(
    "=" * 70
)