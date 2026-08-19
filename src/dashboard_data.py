import os 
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

    # Use deployment-ready SKU summary when available
    deploy_file = "deploy_data/sku_demand_summary.csv"

    if os.path.exists(deploy_file):

        top_products = pd.read_csv(
            deploy_file
        )

        top_products = (
            top_products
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

        return top_products

    # Local/raw-data fallback
    sales = loader.load_sales()

    top_products = (
        sales
        .groupby("sku_id")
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

    deploy_file = "deploy_data/arima_forecast.csv"

    if os.path.exists(deploy_file):

        df = pd.read_csv(
            deploy_file
        )

        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        return df

    # Local fallback
    builder = ForecastingDataBuilder()

    demand_df = builder.build_daily_demand()

    model = ForecastModel()

    return model.arima_forecast(
        demand_df,
        forecast_days=30
    )

import streamlit as st
@st.cache_data
def get_sarima_forecast():

    deploy_file = "deploy_data/sarima_forecast.csv"

    if os.path.exists(deploy_file):

        df = pd.read_csv(
            deploy_file
        )

        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        return df

    # Local fallback
    builder = ForecastingDataBuilder()

    demand_df = builder.build_daily_demand()

    model = ForecastModel()

    return model.sarima_forecast(
        demand_df,
        forecast_days=30
    )

@st.cache_data
def get_inventory_risk():

    # -----------------------------------------
    # Load inventory
    # -----------------------------------------

    inventory = DataLoader().load_inventory()

    # -----------------------------------------
    # Use deployment-ready SKU demand data
    # -----------------------------------------

    deploy_demand_file = (
        "deploy_data/sku_demand_summary.csv"
    )

    if os.path.exists(deploy_demand_file):

        sku_demand = pd.read_csv(
            deploy_demand_file
        )

        inventory = inventory.merge(
            sku_demand[
                [
                    "sku_id",
                    "historical_demand"
                ]
            ],
            on="sku_id",
            how="left"
        )

    else:

        # Local fallback
        sales = DataLoader().load_sales()

        sku_demand = (
            sales
            .groupby("sku_id")["quantity"]
            .sum()
            .reset_index()
        )

        sku_demand.rename(
            columns={
                "quantity": "historical_demand"
            },
            inplace=True
        )

        inventory = inventory.merge(
            sku_demand,
            on="sku_id",
            how="left"
        )

    # -----------------------------------------
    # Fill missing demand
    # -----------------------------------------

    inventory["historical_demand"] = (
        inventory["historical_demand"]
        .fillna(0)
    )

    # -----------------------------------------
    # Average daily demand
    # -----------------------------------------

    inventory["avg_daily_demand"] = (
        inventory["historical_demand"] / 365
    )

    # -----------------------------------------
    # 30-day forecast demand
    # -----------------------------------------

    inventory["forecast_30d_demand"] = (
        inventory["avg_daily_demand"] * 30
    )

    # -----------------------------------------
    # Projected stock
    # -----------------------------------------

    inventory["projected_stock_30d"] = (
        inventory["stock_on_hand"]
        - inventory["forecast_30d_demand"]
    )

    # -----------------------------------------
    # Risk classification
    # -----------------------------------------

    inventory["risk_level"] = "Healthy"

    inventory.loc[
        inventory["projected_stock_30d"]
        <= inventory["safety_stock"],
        "risk_level"
    ] = "Medium"

    inventory.loc[
        inventory["projected_stock_30d"] <= 0,
        "risk_level"
    ] = "High"

    # -----------------------------------------
    # Recommended action
    # -----------------------------------------

    inventory["recommended_action"] = "Monitor"

    inventory.loc[
        inventory["risk_level"] == "Medium",
        "recommended_action"
    ] = "Review Reorder"

    inventory.loc[
        inventory["risk_level"] == "High",
        "recommended_action"
    ] = "Reorder Now"

    # -----------------------------------------
    # Units at risk
    # -----------------------------------------

    inventory["units_at_risk"] = (
        inventory["safety_stock"]
        - inventory["projected_stock_30d"]
    ).clip(lower=0)

    return inventory

@st.cache_data
def get_model_evaluation():

    return get_evaluation_summary()