import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.product_analysis import ProductAnalysis

analysis = ProductAnalysis()

analysis.top_products_details()