from src.data_loader import DataLoader


class DataPreprocessor:
    def __init__(self):
        self.loader = DataLoader()

    def load_data(self):
        sales = self.loader.load_sales()
        inventory = self.loader.load_inventory()
        products = self.loader.load_products()

        return sales, inventory, products

    def basic_info(self):
        sales, inventory, products = self.load_data()

        print("\nSALES")
        print(sales.shape)

        print("\nINVENTORY")
        print(inventory.shape)

        print("\nPRODUCTS")
        print(products.shape)