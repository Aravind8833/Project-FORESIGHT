from src.data_loader import DataLoader

print("TEST STARTED")

loader = DataLoader()

products = loader.load_products()

print("PRODUCTS LOADED SUCCESSFULLY")

print(products.shape)

print(products.head())