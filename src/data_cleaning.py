from src.data_loader import DataLoader
import pandas as pd


class DataCleaner:

    def __init__(self):
        self.loader = DataLoader()

    def clean_sales(self):

        sales = self.loader.load_sales()

        sales["date"] = pd.to_datetime(
            sales["date"]
        )

        sales["promo_id"] = sales["promo_id"].fillna(
            "NO_PROMO"
        )

        return sales

    def show_info(self):

        sales = self.clean_sales()

        print("\n===== CLEANED SALES =====")

        print(sales.dtypes)

        print("\nMissing Values:")
        print(sales.isnull().sum())