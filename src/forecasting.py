import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX


class ForecastingDataBuilder:

    def build_daily_demand(self):

        chunks = pd.read_csv(
            "dataset/retail_clean_dataset/sales_transactions.csv",
            usecols=["date", "sku_id", "quantity"],
            chunksize=500000
        )

        result = []

        for chunk in chunks:

            chunk["date"] = pd.to_datetime(chunk["date"])

            grouped = (
                chunk.groupby(
                    ["date", "sku_id"]
                )["quantity"]
                .sum()
                .reset_index()
            )

            result.append(grouped)

        demand_df = pd.concat(result)

        demand_df = (
            demand_df.groupby(
                ["date", "sku_id"]
            )["quantity"]
            .sum()
            .reset_index()
        )

        print("\n===== FORECAST DATASET =====")
        print(demand_df.head())

        print("\nShape:")
        print(demand_df.shape)

        return demand_df


class ForecastModel:

    def arima_forecast(self, demand_df, forecast_days=30):

        daily_total = (
            demand_df.groupby("date")["quantity"]
            .sum()
            .sort_index()
        )

        model = ARIMA(
            daily_total,
            order=(5, 1, 0)
        )

        fitted_model = model.fit()

        forecast = fitted_model.forecast(
            steps=forecast_days
        )

        forecast_df = pd.DataFrame({
            "date": pd.date_range(
                start=daily_total.index.max() + pd.Timedelta(days=1),
                periods=forecast_days
            ),
            "forecast_quantity": forecast.values
        })

        return forecast_df
    
    def sarima_forecast(self, demand_df, forecast_days=30):

        daily_total = (
            demand_df.groupby("date")["quantity"]
            .sum()
            .sort_index()
        )

        model = SARIMAX(
            daily_total,
            order=(1,1,1),
            seasonal_order=(1,1,1,7)
        )

        fitted_model = model.fit(disp=False)

        forecast = fitted_model.forecast(forecast_days)

        forecast_df = forecast.reset_index()

        forecast_df.columns = [
            "date",
            "forecast_quantity"
        ]

        return forecast_df