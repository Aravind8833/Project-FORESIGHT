from src.data_loader import DataLoader


class ProductAnalysis:

    def __init__(self):
        self.loader = DataLoader()

    def top_products_details(self):

        sales = self.loader.load_sales()

        products = self.loader.load_products()

        top_products = (
            sales.groupby("sku_id")
            .agg(
                total_quantity=("quantity", "sum"),
                total_revenue=("total_value", "sum")
            )
            .reset_index()
        )

        top_products = top_products.sort_values(
            by="total_quantity",
            ascending=False
        ).head(10)

        result = top_products.merge(
            products,
            on="sku_id",
            how="left"
        )

        print("\n===== TOP PRODUCTS DETAILS =====")
        print(
            result[
                [
                    "sku_id",
                    "sku_name",
                    "category",
                    "brand",
                    "total_quantity",
                    "total_revenue"
                ]
            ]
        )