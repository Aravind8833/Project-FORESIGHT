import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from src.forecasting import ForecastingDataBuilder
from src.model_evaluation import ForecastEvaluator


print("Loading demand data...")

builder = ForecastingDataBuilder()

demand_df = builder.build_daily_demand()

print("\nPreparing weekly demand...")

evaluator = ForecastEvaluator()

weekly_df = evaluator.prepare_weekly_demand(
    demand_df
)

print("\nRunning rolling-origin evaluation...")

results_df = evaluator.rolling_origin_evaluate(
    weekly_df,
    max_skus=5,
    horizon=4,
    seasonal_period=4,
    folds=3
)

print("\n===== ROLLING-ORIGIN RESULTS =====")
print(results_df)

summary_df = evaluator.summarize_results(
    results_df
)

print("\n===== FINAL MODEL COMPARISON =====")
print(summary_df)

if not summary_df.empty:

    for _, row in summary_df.iterrows():

        print(
            f"{row['Model']}: "
            f"{row['WAPE_%']:.2f}%"
        )