from src.data_loader import DataLoader


class RecommendationEngine:

    def __init__(self):
        self.loader = DataLoader()

    def generate_reorder_recommendations(self):

        inventory = self.loader.load_inventory()

        risk_items = inventory[
            inventory["stock_on_hand"]
            < inventory["reorder_point"]
        ].copy()

        risk_items["recommended_order_qty"] = (
            risk_items["reorder_point"]
            + risk_items["safety_stock"]
            - risk_items["stock_on_hand"]
        )

        print("\n===== REORDER RECOMMENDATIONS =====")

        print(
            risk_items[
                [
                    "store_id",
                    "sku_id",
                    "stock_on_hand",
                    "reorder_point",
                    "safety_stock",
                    "recommended_order_qty"
                ]
            ].head(20)
        )

        print("\nTotal Reorder Recommendations:")
        print(len(risk_items))