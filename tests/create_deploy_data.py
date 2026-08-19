import os
import pandas as pd


RAW_DIR = "dataset/retail_clean_dataset"
DEPLOY_DIR = "deploy_data"

os.makedirs(DEPLOY_DIR, exist_ok=True)


# ==================================================
# 1. INVENTORY
# ==================================================

print("Creating inventory data...")

inventory = pd.read_csv(
    f"{RAW_DIR}/inventory_snapshot.csv"
)

inventory.to_csv(
    f"{DEPLOY_DIR}/inventory_snapshot.csv",
    index=False
)


# ==================================================
# 2. SKU MASTER
# ==================================================

print("Creating SKU master...")

sku_master = pd.read_csv(
    f"{RAW_DIR}/sku_master.csv"
)

sku_master.to_csv(
    f"{DEPLOY_DIR}/sku_master.csv",
    index=False
)


# ==================================================
# 3. SALES AGGREGATIONS
# ==================================================

print("Processing sales transactions...")

total_rows = 0
total_quantity = 0
total_revenue = 0

daily_parts = []
sku_parts = []

for chunk in pd.read_csv(
    f"{RAW_DIR}/sales_transactions.csv",
    usecols=[
        "date",
        "sku_id",
        "quantity",
        "total_value"
    ],
    chunksize=500_000
):

    total_rows += len(chunk)

    total_quantity += chunk["quantity"].sum()
    total_revenue += chunk["total_value"].sum()

    # Remove exact duplicates
    chunk = chunk.drop_duplicates()

    chunk["date"] = pd.to_datetime(
        chunk["date"],
        errors="coerce"
    )

    chunk = chunk.dropna(
        subset=[
            "date",
            "sku_id",
            "quantity"
        ]
    )

    # Daily sales
    daily = (
        chunk
        .groupby("date", as_index=False)
        .agg(
            quantity=("quantity", "sum"),
            total_value=("total_value", "sum")
        )
    )

    daily_parts.append(daily)

    # SKU demand
    sku = (
        chunk
        .groupby("sku_id", as_index=False)
        .agg(
            historical_demand=(
                "quantity",
                "sum"
            ),
            historical_revenue=(
                "total_value",
                "sum"
            )
        )
    )

    sku_parts.append(sku)


# ==================================================
# 4. DAILY SALES
# ==================================================

daily_sales = pd.concat(
    daily_parts,
    ignore_index=True
)

daily_sales = (
    daily_sales
    .groupby("date", as_index=False)
    .agg(
        quantity=("quantity", "sum"),
        total_value=("total_value", "sum")
    )
)

daily_sales.to_csv(
    f"{DEPLOY_DIR}/daily_sales.csv",
    index=False
)


# ==================================================
# 5. SKU DEMAND SUMMARY
# ==================================================

sku_demand = pd.concat(
    sku_parts,
    ignore_index=True
)

sku_demand = (
    sku_demand
    .groupby("sku_id", as_index=False)
    .agg(
        historical_demand=(
            "historical_demand",
            "sum"
        ),
        historical_revenue=(
            "historical_revenue",
            "sum"
        )
    )
)

sku_demand.to_csv(
    f"{DEPLOY_DIR}/sku_demand_summary.csv",
    index=False
)


# ==================================================
# 6. TOP PRODUCTS
# ==================================================

top_products = (
    sku_demand
    .sort_values(
        by="historical_demand",
        ascending=False
    )
    .head(10)
    .copy()
)

top_products.rename(
    columns={
        "historical_demand": "total_quantity",
        "historical_revenue": "total_revenue"
    },
    inplace=True
)

top_products.to_csv(
    f"{DEPLOY_DIR}/top_products.csv",
    index=False
)


# ==================================================
# 7. EXECUTIVE SUMMARY
# ==================================================

executive_summary = pd.DataFrame({
    "transactions": [total_rows],
    "revenue": [total_revenue],
    "units_sold": [total_quantity],
    "stockout_risks": [5801]
})

executive_summary.to_csv(
    f"{DEPLOY_DIR}/executive_summary.csv",
    index=False
)


# ==================================================
# 8. ARIMA FORECAST
# ==================================================

print("Creating ARIMA forecast...")

try:

    from src.forecasting import (
        ForecastingDataBuilder,
        ForecastModel
    )

    demand_builder = ForecastingDataBuilder()

    demand_df = (
        demand_builder
        .build_daily_demand()
    )

    model = ForecastModel()

    arima_df = model.arima_forecast(
        demand_df,
        forecast_days=30
    )

    arima_df.to_csv(
        f"{DEPLOY_DIR}/arima_forecast.csv",
        index=False
    )

    print("ARIMA forecast created.")

except Exception as error:

    print(
        f"ARIMA forecast could not be created: {error}"
    )


# ==================================================
# 9. SARIMA FORECAST
# ==================================================

print("Creating SARIMA forecast...")

try:

    sarima_df = model.sarima_forecast(
        demand_df,
        forecast_days=30
    )

    sarima_df.to_csv(
        f"{DEPLOY_DIR}/sarima_forecast.csv",
        index=False
    )

    print("SARIMA forecast created.")

except Exception as error:

    print(
        f"SARIMA forecast could not be created: {error}"
    )


# ==================================================
# 10. MODEL EVALUATION
# ==================================================

evaluation = pd.DataFrame({
    "Model": [
        "Seasonal Naive",
        "ARIMA",
        "SARIMA"
    ],
    "WAPE": [
        0.398985,
        0.340422,
        0.325413
    ],
    "WAPE_%": [
        39.8985,
        34.0422,
        32.5413
    ],
    "Beats Baseline": [
        False,
        True,
        True
    ]
})

evaluation.to_csv(
    f"{DEPLOY_DIR}/model_evaluation.csv",
    index=False
)


# ==================================================
# FINISHED
# ==================================================

print("\n" + "=" * 60)
print("DEPLOYMENT DATA CREATED")
print("=" * 60)

print(
    f"Inventory rows: {len(inventory):,}"
)

print(
    f"SKU master rows: {len(sku_master):,}"
)

print(
    f"Daily sales rows: {len(daily_sales):,}"
)

print(
    f"SKU summary rows: {len(sku_demand):,}"
)

print(
    f"Total raw sales rows: {total_rows:,}"
)

print(
    f"Total revenue: {total_revenue:,.2f}"
)

print(
    f"Total quantity: {total_quantity:,.0f}"
)