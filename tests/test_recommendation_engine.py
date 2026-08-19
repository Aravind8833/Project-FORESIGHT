import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.recommendation_engine import RecommendationEngine

engine = RecommendationEngine()

engine.generate_reorder_recommendations()