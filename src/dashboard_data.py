import pandas as pd
import streamlit as st
from src.forecasting import (
    ForecastingDataBuilder,
    ForecastModel
)

from src.data_loader import DataLoader
from src.model_evaluation import get_evaluation_summary

import streamlit as st
@st.cache_data
def get_executive_summary():

    loader = DataLoader()

    sales = loader.load_sales()

    return {
        "transactions": len(sales),
        "revenue": sales["total_value"].sum(),
        "units_sold": sales["quantity"].sum(),
        "stockout_risks": 5801
    }

import streamlit as st
@st.cache_data
def get_daily_sales():

    loader = DataLoader()

    sales = loader.load_sales()

    daily_sales = (
        sales.groupby("date")["total_value"]
        .sum()
        .reset_index()
    )

    return daily_sales

import streamlit as st
@st.cache_data
def get_top_products():

    loader = DataLoader()

    sales = loader.load_sales()

    top_products = (
        sales.groupby("sku_id")
        .agg(
            total_quantity=("quantity", "sum"),
            total_revenue=("total_value", "sum")
        )
        .reset_index()
        .sort_values(
            by="total_quantity",
            ascending=False
        )
        .head(10)
    )

    return top_products

import streamlit as st
@st.cache_data
def get_forecast_data():

    loader = DataLoader()

    sales = loader.load_sales()

    forecast_data = (
        sales.groupby(
            ["date", "sku_id"]
        )["quantity"]
        .sum()
        .reset_index()
    )

    return forecast_data

import streamlit as st
@st.cache_data
def get_arima_forecast():

    builder = ForecastingDataBuilder()

    demand_df = builder.build_daily_demand()

    model = ForecastModel()

    forecast_df = model.arima_forecast(
        demand_df,
        forecast_days=30
    )

    return forecast_df

import streamlit as st
@st.cache_data
def get_sarima_forecast():

    demand_df = (
        ForecastingDataBuilder()
        .build_daily_demand()
    )

    forecast_df = (
        ForecastModel()
        .sarima_forecast(
            demand_df,
            forecast_days=30
        )
    )

    return forecast_df

@st.cache_data
def get_inventory_risk():

    loader = DataLoader()

    inventory = loader.load_inventory()

    inventory["last_restock_date"] = pd.to_datetime(
        inventory["last_restock_date"]
    )

    # keep your existing demand/risk calculations here

    # --------------------------------
    # Load sales data in chunks
    # --------------------------------

    chunks = pd.read_csv(
        "dataset/retail_clean_dataset/sales_transactions.csv",
        usecols=["sku_id", "quantity"],
        chunksize=500000
    )

    sales_parts = []

    for chunk in chunks:

        grouped = (
            chunk.groupby("sku_id")["quantity"]
            .sum()
            .reset_index()
        )

        sales_parts.append(grouped)

    sales = pd.concat(
        sales_parts,
        ignore_index=True
    )

    sales = (
        sales.groupby("sku_id")["quantity"]
        .sum()
        .reset_index()
    )

    sales.rename(
        columns={
            "quantity": "historical_demand"
        },
        inplace=True
    )

    # --------------------------------
    # Merge inventory + demand
    # --------------------------------

    inventory = inventory.merge(
        sales,
        on="sku_id",
        how="left"
    )

    inventory["historical_demand"] = (
        inventory["historical_demand"]
        .fillna(0)
    )

    # --------------------------------
    # Estimate daily demand
    # --------------------------------

    inventory["avg_daily_demand"] = (
        inventory["historical_demand"] / 365
    )

    # --------------------------------
    # Estimate 30-day demand
    # --------------------------------

    inventory["forecast_30d_demand"] = (
        inventory["avg_daily_demand"] * 30
    )

    # --------------------------------
    # Projected stock after 30 days
    # --------------------------------

    inventory["projected_stock_30d"] = (
        inventory["stock_on_hand"]
        - inventory["forecast_30d_demand"]
    )

    # --------------------------------
    # Risk classification
    # --------------------------------

    inventory["risk_level"] = "Healthy"

    inventory.loc[
        inventory["projected_stock_30d"] <= inventory["safety_stock"],
        "risk_level"
    ] = "Medium"

    inventory.loc[
        inventory["projected_stock_30d"] <= 0,
        "risk_level"
    ] = "High"

    # --------------------------------
    # Recommended action
    # --------------------------------

    inventory["recommended_action"] = "Monitor"

    inventory.loc[
        inventory["risk_level"] == "Medium",
        "recommended_action"
    ] = "Review Reorder"

    inventory.loc[
        inventory["risk_level"] == "High",
        "recommended_action"
    ] = "Reorder Now"

    # --------------------------------
    # Units at risk
    # --------------------------------

    inventory["units_at_risk"] = (
        inventory["safety_stock"]
        - inventory["projected_stock_30d"]
    )

    inventory["units_at_risk"] = (
        inventory["units_at_risk"]
        .clip(lower=0)
    )

    return inventory

@st.cache_data
def get_model_evaluation():

    return get_evaluation_summary()