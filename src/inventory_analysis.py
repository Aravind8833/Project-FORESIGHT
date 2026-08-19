from src.data_loader import DataLoader


class InventoryAnalysis:

    def __init__(self):
        self.loader = DataLoader()

    def inventory_summary(self):

        inventory = self.loader.load_inventory()

        print("\n===== INVENTORY SUMMARY =====")

        print("Shape:")
        print(inventory.shape)

        print("\nColumns:")
        print(inventory.columns.tolist())

        print("\nInventory Statistics:")
        print(
            inventory[
                [
                    "stock_on_hand",
                    "reorder_point",
                    "safety_stock"
                ]
            ].describe()
        )

        stockout_risk = inventory[
            inventory["stock_on_hand"]
            < inventory["reorder_point"]
        ]

        print("\nPotential Stockout Risk SKUs:")
        print(len(stockout_risk))