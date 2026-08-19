import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.eda import EDA

eda = EDA()

eda.sales_summary()
eda.top_products()