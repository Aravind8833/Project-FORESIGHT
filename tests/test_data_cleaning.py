import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.data_cleaning import DataCleaner

cleaner = DataCleaner()
cleaner.show_info()