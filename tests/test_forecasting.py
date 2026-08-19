import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.forecasting import (
    ForecastingDataBuilder,
    ForecastModel
)

print("Loading demand data...")

builder = ForecastingDataBuilder()

demand_df = builder.build_daily_demand()

print("Demand data loaded.")
print(demand_df.head())

print("\nRunning ARIMA forecast...")

model = ForecastModel()

forecast_df = model.arima_forecast(
    demand_df,
    forecast_days=30
)

print("\n===== ARIMA FORECAST =====")
print(forecast_df.head())