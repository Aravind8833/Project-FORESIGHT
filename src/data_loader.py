import os
import pandas as pd


class DataLoader:

    def __init__(
        self,
        dataset_path="dataset/retail_clean_dataset"
    ):
        self.dataset_path = dataset_path

    # ==================================================
    # SALES
    # ==================================================

    def load_sales(
        self,
        nrows=None,
        chunksize=500_000
    ):
        """
        Load the full sales dataset in chunks.

        Cleaning:
        - remove exact duplicate rows
        - convert date
        - remove rows missing core fields
        - aggregate to date + store_id + sku_id + channel
        """

        path = os.path.join(
            self.dataset_path,
            "sales_transactions.csv"
        )

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Sales file not found: {path}"
            )

        usecols = [
            "date",
            "receipt_id",
            "store_id",
            "sku_id",
            "customer_id",
            "quantity",
            "unit_price",
            "total_value",
            "channel",
            "discount_pct",
            "promo_id",
        ]

        # --------------------------------------------------
        # Sample / limited load
        # --------------------------------------------------

        if nrows is not None:

            df = pd.read_csv(
                path,
                usecols=usecols,
                nrows=nrows
            )

            return self._clean_sales(df)

        # --------------------------------------------------
        # Full load in chunks
        # --------------------------------------------------

        processed_chunks = []

        for chunk in pd.read_csv(
            path,
            usecols=usecols,
            chunksize=chunksize
        ):

            # Remove exact duplicate transaction rows
            chunk = chunk.drop_duplicates()

            # Convert date
            chunk["date"] = pd.to_datetime(
                chunk["date"],
                errors="coerce"
            )

            # Remove invalid core records
            chunk = chunk.dropna(
                subset=[
                    "date",
                    "sku_id",
                    "quantity"
                ]
            )

            # Aggregate transaction-level rows
            # to the business reporting grain.
            chunk = (
                chunk
                .groupby(
                    [
                        "date",
                        "store_id",
                        "sku_id",
                        "channel"
                    ],
                    as_index=False
                )
                .agg(
                    quantity=("quantity", "sum"),
                    total_value=("total_value", "sum"),
                    unit_price=("unit_price", "mean"),
                    discount_pct=("discount_pct", "mean"),
                )
            )

            processed_chunks.append(chunk)

        if not processed_chunks:
            return pd.DataFrame()

        sales = pd.concat(
            processed_chunks,
            ignore_index=True
        )

        # --------------------------------------------------
        # Final aggregation across chunks
        # --------------------------------------------------

        sales = (
            sales
            .groupby(
                [
                    "date",
                    "store_id",
                    "sku_id",
                    "channel"
                ],
                as_index=False
            )
            .agg(
                quantity=("quantity", "sum"),
                total_value=("total_value", "sum"),
                unit_price=("unit_price", "mean"),
                discount_pct=("discount_pct", "mean"),
            )
        )

        return sales

    # ==================================================
    # CLEAN SAMPLE
    # ==================================================

    def _clean_sales(self, df):

        df = df.copy()

        df = df.drop_duplicates()

        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        df = df.dropna(
            subset=[
                "date",
                "sku_id",
                "quantity"
            ]
        )

        return (
            df
            .groupby(
                [
                    "date",
                    "store_id",
                    "sku_id",
                    "channel"
                ],
                as_index=False
            )
            .agg(
                quantity=("quantity", "sum"),
                total_value=("total_value", "sum"),
                unit_price=("unit_price", "mean"),
                discount_pct=("discount_pct", "mean"),
            )
        )

    # ==================================================
    # INVENTORY
    # ==================================================

    def load_inventory(self):

        path = os.path.join(
            self.dataset_path,
            "inventory_snapshot.csv"
        )

        return pd.read_csv(path)

    # ==================================================
    # PRODUCTS
    # ==================================================

    def load_products(self):

        path = os.path.join(
            self.dataset_path,
            "sku_master.csv"
        )

        return pd.read_csv(path)

    # ==================================================
    # CUSTOMERS
    # ==================================================

    def load_customers(self):

        path = os.path.join(
            self.dataset_path,
            "customer_master.csv"
        )

        return pd.read_csv(path)

    # ==================================================
    # PROMOTIONS
    # ==================================================

    def load_promotions(self):

        path = os.path.join(
            self.dataset_path,
            "promotions.csv"
        )

        return pd.read_csv(path)

    # ==================================================
    # STORES
    # ==================================================

    def load_stores(self):

        path = os.path.join(
            self.dataset_path,
            "store_master.csv"
        )

        return pd.read_csv(path)

    # ==================================================
    # INVENTORY FLAGS
    # ==================================================

    def load_flags(self):

        path = os.path.join(
            self.dataset_path,
            "sku_inventory_flags.csv"
        )

        return pd.read_csv(path)