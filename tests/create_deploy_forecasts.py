import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX

INPUT_FILE = "deploy_data/daily_sales.csv"

daily = pd.read_csv(INPUT_FILE)

daily["date"] = pd.to_datetime(
    daily["date"],
    errors="coerce"
)

daily = daily.dropna(
    subset=["date", "quantity"]
)

daily = (
    daily
    .sort_values("date")
    .groupby("date", as_index=False)["quantity"]
    .sum()
)

series = (
    daily
    .set_index("date")["quantity"]
    .asfreq("D")
    .fillna(0)
)

forecast_days = 30

# ----------------------------
# ARIMA
# ----------------------------

arima_model = ARIMA(
    series,
    order=(1, 1, 1)
)

arima_fit = arima_model.fit()

arima_pred = arima_fit.forecast(
    steps=forecast_days
)

future_dates = pd.date_range(
    start=series.index.max() + pd.Timedelta(days=1),
    periods=forecast_days,
    freq="D"
)

arima_df = pd.DataFrame({
    "date": future_dates,
    "forecast_quantity": arima_pred.values
})

arima_df.to_csv(
    "deploy_data/arima_forecast.csv",
    index=False
)

# ----------------------------
# SARIMA
# ----------------------------

sarima_model = SARIMAX(
    series,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 7),
    enforce_stationarity=False,
    enforce_invertibility=False
)

sarima_fit = sarima_model.fit(
    disp=False
)

sarima_pred = sarima_fit.forecast(
    steps=forecast_days
)

sarima_df = pd.DataFrame({
    "date": future_dates,
    "forecast_quantity": sarima_pred.values
})

sarima_df.to_csv(
    "deploy_data/sarima_forecast.csv",
    index=False
)

print("Deployment forecasts created successfully.")
print(f"ARIMA rows: {len(arima_df):,}")
print(f"SARIMA rows: {len(sarima_df):,}")