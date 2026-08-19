import os
import pandas as pd


class DataLoader:

    def __init__(
        self,
        dataset_path="dataset/retail_clean_dataset",
        deploy_path="deploy_data"
    ):
        self.dataset_path = dataset_path
        self.deploy_path = deploy_path

    def _path(self, filename):
        deploy_file = os.path.join(
            self.deploy_path,
            filename
        )

        raw_file = os.path.join(
            self.dataset_path,
            filename
        )

        if os.path.exists(deploy_file):
            return deploy_file

        return raw_file

    # ==================================================
    # SALES
    # ==================================================

    def load_sales(self, nrows=None, chunksize=500_000):

        # Deployment version
        deploy_sales = os.path.join(
            self.deploy_path,
            "daily_sales.csv"
        )

        if os.path.exists(deploy_sales):

            df = pd.read_csv(deploy_sales)

            df["date"] = pd.to_datetime(
                df["date"],
                errors="coerce"
            )

            return df.dropna(
                subset=["date"]
            )

        # Local raw-data version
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
            "store_id",
            "sku_id",
            "quantity",
            "total_value",
            "channel",
            "unit_price",
            "discount_pct",
        ]

        if nrows is not None:

            df = pd.read_csv(
                path,
                usecols=usecols,
                nrows=nrows
            )

            return self._clean_sales(df)

        parts = []

        for chunk in pd.read_csv(
            path,
            usecols=usecols,
            chunksize=chunksize
        ):

            chunk = chunk.drop_duplicates()

            chunk["date"] = pd.to_datetime(
                chunk["date"],
                errors="coerce"
            )

            chunk = chunk.dropna(
                subset=[
                    "date",
                    "sku_id",
                    "quantity"
                ]
            )

            grouped = (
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
                    discount_pct=("discount_pct", "mean")
                )
            )

            parts.append(grouped)

        if not parts:
            return pd.DataFrame()

        sales = pd.concat(
            parts,
            ignore_index=True
        )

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
                discount_pct=("discount_pct", "mean")
            )
        )

        return sales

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
                discount_pct=("discount_pct", "mean")
            )
        )

    # ==================================================
    # INVENTORY
    # ==================================================

    def load_inventory(self):

        return pd.read_csv(
            self._path(
                "inventory_snapshot.csv"
            )
        )

    # ==================================================
    # PRODUCTS
    # ==================================================

    def load_products(self):

        return pd.read_csv(
            self._path("sku_master.csv")
        )

    # ==================================================
    # CUSTOMERS
    # ==================================================

    def load_customers(self):

        raw_file = os.path.join(
            self.dataset_path,
            "customer_master.csv"
        )

        if os.path.exists(raw_file):
            return pd.read_csv(raw_file)

        return pd.DataFrame()

    # ==================================================
    # PROMOTIONS
    # ==================================================

    def load_promotions(self):

        raw_file = os.path.join(
            self.dataset_path,
            "promotions.csv"
        )

        if os.path.exists(raw_file):
            return pd.read_csv(raw_file)

        return pd.DataFrame()

    # ==================================================
    # STORES
    # ==================================================

    def load_stores(self):

        raw_file = os.path.join(
            self.dataset_path,
            "store_master.csv"
        )

        if os.path.exists(raw_file):
            return pd.read_csv(raw_file)

        return pd.DataFrame()

    # ==================================================
    # INVENTORY FLAGS
    # ==================================================

    def load_flags(self):

        raw_file = os.path.join(
            self.dataset_path,
            "sku_inventory_flags.csv"
        )

        if os.path.exists(raw_file):
            return pd.read_csv(raw_file)

        return pd.DataFrame()