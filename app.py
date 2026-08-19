import time

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

from src.dashboard_data import (
    get_executive_summary,
    get_daily_sales,
    get_top_products,
    get_forecast_data,
    get_arima_forecast,
    get_sarima_forecast,
    get_inventory_risk,
    get_model_evaluation,
)


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Project FORESIGHT",
    page_icon="📈",
    layout="wide",
)


# ==================================================
# LOADING SCREEN
# ==================================================

if "loaded" not in st.session_state:

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.markdown(
            """
            <div style="
                text-align:center;
                padding:30px;
                border-radius:15px;
                background:#111827;
                border:1px solid #374151;
                margin-top:200px;
            ">
                <h2>📈 PROJECT FORESIGHT</h2>
                <p>Loading Dashboard...</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

    st.session_state.loaded = True
    st.rerun()


# ==================================================
# KPI CARD FUNCTION
# ==================================================

def metric_card(title, value):

    st.markdown(
        f"""
        <div style="
            background-color:#111827;
            padding:20px;
            border-radius:12px;
            border:1px solid #374151;
            text-align:center;
        ">
            <h5>{title}</h5>
            <h2>{value}</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("📈 Project FORESIGHT")

dashboard = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Home",
        "🏠 Executive Summary",
        "📊 Sales Analytics",
        "🏆 Top Products",
        "🔮 Demand Forecast",
        "📦 Inventory Intelligence",
        "⚠️ Risk Dashboard",
        "🔎 Product Details",
    ],
)


# ==================================================
# HEADER
# ==================================================

st.title("📈 PROJECT FORESIGHT")

st.subheader(
    "AI-Powered Demand & Inventory Intelligence Platform"
)

st.caption(
    "Python | Pandas | Streamlit | Plotly | FastAPI"
)

st.markdown(
    """
    <style>
    [data-testid="collapsedControl"] {
        display:block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==================================================
# HOME
# ==================================================

if dashboard == "🏠 Home":

    st.image(
        "assets/banner.png",
        use_container_width=True,
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
            ### 🎯 Project Goal

            Predict future product demand,
            identify stock risks,
            and provide business insights
            using historical sales data.
            """
        )

    with col2:

        st.success(
            """
            ### 🚀 Key Features

            ✅ Executive Dashboard

            ✅ Demand Forecasting

            ✅ Sales Analytics

            ✅ Inventory Intelligence

            ✅ Risk Dashboard

            ✅ Product Details

            ✅ FastAPI Scoring Service
            """
        )

    st.markdown("---")

    st.subheader("📋 Project Modules")

    st.write(
        """
        1. Executive Summary Dashboard
        2. Demand Forecasting
        3. Sales Analytics
        4. Top Products Analysis
        5. Inventory Intelligence
        6. Risk Dashboard
        7. Product Details
        8. FastAPI Scoring Service
        """
    )

    st.markdown("---")

    st.subheader("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Sales Records",
            "9,972,038",
        )

    with col2:
        st.metric(
            "Forecast Records",
            "4,143,561",
        )

    with col3:
        st.metric(
            "Stockout Risk SKUs",
            "5,801",
        )

    st.markdown("---")

    st.success(
        "Welcome to Project FORESIGHT — AI-Powered Demand & Inventory Intelligence Platform."
    )


# ==================================================
# EXECUTIVE SUMMARY
# ==================================================

elif dashboard == "🏠 Executive Summary":

    summary = get_executive_summary()

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        metric_card(
            "Transactions",
            f"{summary['transactions']:,}",
        )

    with col2:

        metric_card(
            "Revenue",
            f"₹{summary['revenue']:,.0f}",
        )

    with col3:

        metric_card(
            "Units Sold",
            f"{summary['units_sold']:,}",
        )

    with col4:

        metric_card(
            "Stockout Risks",
            f"{summary['stockout_risks']:,}",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.success(
        "🚀 Project FORESIGHT helps businesses forecast demand, detect stock risks, and optimize inventory decisions."
    )

    st.markdown("### ✨ Features")

    st.markdown(
        """
        - AI Demand Forecasting
        - Sales Analytics
        - Product Performance Analysis
        - Inventory Intelligence
        - Interactive Dashboards
        - Exportable Reports
        - FastAPI Scoring Service
        """
    )

    st.markdown("---")

# ==================================================
# SALES ANALYTICS
# ==================================================

elif dashboard == "📊 Sales Analytics":

    st.header("📊 Sales Analytics")

    daily_sales = get_daily_sales()

    tab1, tab2 = st.tabs(
        [
            "📈 Revenue Trend",
            "📋 Data",
        ]
    )

    with tab1:

        fig = px.line(
            daily_sales,
            x="date",
            y="total_value",
            title="Daily Revenue Trend",
        )

        st.plotly_chart(
            fig,
            width="stretch",
        )

    with tab2:

        st.dataframe(
            daily_sales,
            width="stretch",
        )

        csv = daily_sales.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download Sales Data",
            csv,
            "sales_report.csv",
            "text/csv",
        )


# ==================================================
# TOP PRODUCTS
# ==================================================

elif dashboard == "🏆 Top Products":

    st.header("🏆 Top 10 Products")

    top_products = get_top_products()

    fig = px.bar(
        top_products,
        x="sku_id",
        y="total_quantity",
        title="Top Products by Quantity Sold",
    )

    st.plotly_chart(
        fig,
        width="stretch",
    )

    st.dataframe(
        top_products,
        width="stretch",
    )

    csv = top_products.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Top Products",
        csv,
        "top_products.csv",
        "text/csv",
    )


# ==================================================
# DEMAND FORECAST
# ==================================================

elif dashboard == "🔮 Demand Forecast":

    st.header("🔮 Demand Forecast Models")

    # Load both models once
    arima_df = get_arima_forecast()
    sarima_df = get_sarima_forecast()

    tab1, tab2 = st.tabs(
        [
            "🔮 ARIMA Forecast",
            "📈 SARIMA Forecast",
        ]
    )

    # ==================================================
    # ARIMA
    # ==================================================

    with tab1:

        st.subheader("ARIMA Forecast")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Forecast Period",
                "30 Days",
            )

        with col2:

            st.metric(
                "Average Demand",
                f"{arima_df['forecast_quantity'].mean():,.0f}",
            )

        with col3:

            st.metric(
                "Peak Demand",
                f"{arima_df['forecast_quantity'].max():,.0f}",
            )

        fig = px.line(
            arima_df,
            x="date",
            y="forecast_quantity",
            title="ARIMA 30-Day Demand Forecast",
        )

        st.plotly_chart(
            fig,
            width="stretch",
        )

        st.dataframe(
            arima_df,
            width="stretch",
        )

        arima_csv = arima_df.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download ARIMA Forecast",
            arima_csv,
            "arima_forecast.csv",
            "text/csv",
        )

        st.success(
            "✅ ARIMA forecast generated successfully."
        )


    # ==================================================
    # SARIMA
    # ==================================================

    with tab2:

        st.subheader("SARIMA Forecast")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Forecast Period",
                "30 Days",
            )

        with col2:

            st.metric(
                "Average Demand",
                f"{sarima_df['forecast_quantity'].mean():,.0f}",
            )

        with col3:

            st.metric(
                "Peak Demand",
                f"{sarima_df['forecast_quantity'].max():,.0f}",
            )

        fig = px.line(
            sarima_df,
            x="date",
            y="forecast_quantity",
            title="SARIMA 30-Day Demand Forecast",
        )

        st.plotly_chart(
            fig,
            width="stretch",
        )

        st.dataframe(
            sarima_df,
            width="stretch",
        )

        sarima_csv = sarima_df.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download SARIMA Forecast",
            sarima_csv,
            "sarima_forecast.csv",
            "text/csv",
        )

        st.success(
            "✅ SARIMA forecast generated successfully."
        )

# ==================================================
# MODEL EVALUATION
# ==================================================

    st.markdown("---")

    st.subheader("📊 Forecast Model Evaluation")

    evaluation_df = get_model_evaluation()

    evaluation_display = evaluation_df[
        [
            "Model",
            "WAPE_%",
            "Beats Baseline",
        ]
    ].copy()

    evaluation_display["WAPE_%"] = (
        evaluation_display["WAPE_%"]
        .round(2)
    )

    evaluation_display["Result"] = (
        evaluation_display["Beats Baseline"]
        .apply(
            lambda x:
            "✅ Better than Baseline"
            if x
            else "Baseline"
        )
    )

    evaluation_display = evaluation_display[
        [
            "Model",
            "WAPE_%",
            "Result",
        ]
    ]

    st.dataframe(
        evaluation_display,
        width="stretch",
    )

    best_model = evaluation_df.loc[
        evaluation_df["WAPE"].idxmin(),
        "Model",
    ]

    best_wape = evaluation_df.loc[
        evaluation_df["WAPE"].idxmin(),
        "WAPE_%",
    ]

    st.success(
        f"🏆 Selected Model: {best_model} "
        f"({best_wape:.2f}% WAPE)"
    )


# ==================================================
# INVENTORY INTELLIGENCE
# ==================================================

elif dashboard == "📦 Inventory Intelligence":

    st.header("📦 Inventory Intelligence")

    inventory_df = get_inventory_risk()

    high_risk = (
        inventory_df["risk_level"] == "High"
    ).sum()

    medium_risk = (
        inventory_df["risk_level"] == "Medium"
    ).sum()

    healthy = (
        inventory_df["risk_level"] == "Healthy"
    ).sum()

    total_units_at_risk = (
        inventory_df["units_at_risk"].sum()
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "🔴 High Risk",
            f"{high_risk:,}",
        )

    with col2:

        st.metric(
            "🟡 Medium Risk",
            f"{medium_risk:,}",
        )

    with col3:

        st.metric(
            "🟢 Healthy",
            f"{healthy:,}",
        )

    with col4:

        st.metric(
            "📦 Units at Risk",
            f"{total_units_at_risk:,.0f}",
        )

    st.markdown("---")

    risk_chart = (
        inventory_df["risk_level"]
        .value_counts()
        .reset_index()
    )

    risk_chart.columns = [
        "risk_level",
        "count",
    ]

    fig = px.pie(
        risk_chart,
        names="risk_level",
        values="count",
        title="Inventory Risk Distribution",
    )

    st.plotly_chart(
        fig,
        width="stretch",
    )

    st.markdown("---")

    st.subheader("🎯 Inventory Decisioning")

    decision_df = inventory_df.copy()

    decision_df["stockout_risk_score"] = (
        decision_df["forecast_30d_demand"]
        - decision_df["stock_on_hand"]
    )

    decision_df["overstock_score"] = (
        decision_df["stock_on_hand"]
        - (
            decision_df["forecast_30d_demand"]
            * 2
        )
    )

    decision_df["decision"] = "Healthy"

    decision_df.loc[
        decision_df["stockout_risk_score"] > 0,
        "decision",
    ] = "Reorder Now"

    decision_df.loc[
        decision_df["overstock_score"] > 0,
        "decision",
    ] = "Markdown / Clear"

    decision_df.loc[
        (
            decision_df["stockout_risk_score"] > 0
        )
        &
        (
            decision_df["overstock_score"] > 0
        ),
        "decision",
    ] = "Watch / Volatile"

    decision_counts = (
        decision_df["decision"]
        .value_counts()
        .reset_index()
    )

    decision_counts.columns = [
        "decision",
        "sku_count",
    ]

    decision_fig = px.bar(
        decision_counts,
        x="decision",
        y="sku_count",
        title="Inventory Decision Categories",
    )

    st.plotly_chart(
        decision_fig,
        width="stretch",
    )

    st.subheader("🚨 Priority Inventory Actions")

    priority_df = (
        inventory_df[
            inventory_df["risk_level"].isin(
                [
                    "High",
                    "Medium",
                ]
            )
        ]
        .sort_values(
            by="units_at_risk",
            ascending=False,
        )
    )

    display_columns = [
        "store_id",
        "sku_id",
        "stock_on_hand",
        "reorder_point",
        "safety_stock",
        "avg_daily_demand",
        "forecast_30d_demand",
        "projected_stock_30d",
        "risk_level",
        "recommended_action",
        "units_at_risk",
    ]

    st.dataframe(
        priority_df[display_columns],
        width="stretch",
    )

    inventory_csv = inventory_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Inventory Risk Report",
        inventory_csv,
        "inventory_risk_report.csv",
        "text/csv",
    )

    st.info(
        "ℹ️ Risk is estimated from historical SKU demand "
        "and projected 30-day demand against current stock "
        "and safety stock."
    )


# ==================================================
# RISK DASHBOARD
# ==================================================

elif dashboard == "⚠️ Risk Dashboard":

    st.header("⚠️ Risk Dashboard")

    inventory_df = get_inventory_risk()

    risk_df = inventory_df.copy()

    risk_df["stockout_flag"] = (
        risk_df["projected_stock_30d"]
        <= risk_df["safety_stock"]
    )

    risk_df["overstock_flag"] = (
        risk_df["stock_on_hand"]
        >= (
            risk_df["forecast_30d_demand"]
            * 2
        )
    )

    risk_df["decision"] = "Healthy"

    risk_df.loc[
        risk_df["stockout_flag"]
        & ~risk_df["overstock_flag"],
        "decision",
    ] = "Reorder Now"

    risk_df.loc[
        ~risk_df["stockout_flag"]
        & risk_df["overstock_flag"],
        "decision",
    ] = "Markdown / Clear"

    risk_df.loc[
        risk_df["stockout_flag"]
        & risk_df["overstock_flag"],
        "decision",
    ] = "Watch / Volatile"

    reorder_count = (
        risk_df["decision"] == "Reorder Now"
    ).sum()

    markdown_count = (
        risk_df["decision"] == "Markdown / Clear"
    ).sum()

    watch_count = (
        risk_df["decision"] == "Watch / Volatile"
    ).sum()

    healthy_count = (
        risk_df["decision"] == "Healthy"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "🔴 Reorder Now",
            f"{reorder_count:,}",
        )

    with col2:

        st.metric(
            "🟠 Markdown / Clear",
            f"{markdown_count:,}",
        )

    with col3:

        st.metric(
            "🟡 Watch / Volatile",
            f"{watch_count:,}",
        )

    with col4:

        st.metric(
            "🟢 Healthy",
            f"{healthy_count:,}",
        )

    st.markdown("---")

    decision_counts = (
        risk_df["decision"]
        .value_counts()
        .reset_index()
    )

    decision_counts.columns = [
        "decision",
        "sku_count",
    ]

    fig = px.bar(
        decision_counts,
        x="decision",
        y="sku_count",
        title="Risk Decision Distribution",
    )

    st.plotly_chart(
        fig,
        width="stretch",
    )

    st.subheader(
        "🎯 Stockout vs Overstock Decision View"
    )

    grid_df = risk_df[
        [
            "sku_id",
            "store_id",
            "stock_on_hand",
            "forecast_30d_demand",
            "projected_stock_30d",
            "safety_stock",
            "risk_level",
            "decision",
        ]
    ].copy()

    st.dataframe(
        grid_df,
        width="stretch",
    )

    st.subheader("🚨 Priority Risks")

    priority_risks = risk_df[
        risk_df["decision"].isin(
            [
                "Reorder Now",
                "Markdown / Clear",
                "Watch / Volatile",
            ]
        )
    ].copy()

    priority_risks = priority_risks.sort_values(
        by="units_at_risk",
        ascending=False,
    )

    st.dataframe(
        priority_risks[
            [
                "store_id",
                "sku_id",
                "stock_on_hand",
                "reorder_point",
                "safety_stock",
                "forecast_30d_demand",
                "projected_stock_30d",
                "risk_level",
                "decision",
                "recommended_action",
                "units_at_risk",
            ]
        ],
        width="stretch",
    )

    risk_csv = risk_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Risk Dashboard CSV",
        risk_csv,
        "risk_dashboard.csv",
        "text/csv",
    )


# ==================================================
# PRODUCT DETAILS
# ==================================================

elif dashboard == "🔎 Product Details":

    st.header("🔎 Product Details")

    inventory_df = get_inventory_risk()

    sku_list = (
        inventory_df["sku_id"]
        .dropna()
        .drop_duplicates()
        .sort_values()
        .tolist()
    )

    selected_sku = st.selectbox(
        "Select SKU",
        sku_list,
    )

    product_df = inventory_df[
        inventory_df["sku_id"] == selected_sku
    ].copy()

    if product_df.empty:

        st.warning(
            "No inventory information is available for this SKU."
        )

    else:

        product = product_df.iloc[0]

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Stock on Hand",
                f"{product['stock_on_hand']:,.0f}",
            )

        with col2:

            st.metric(
                "Reorder Point",
                f"{product['reorder_point']:,.0f}",
            )

        with col3:

            st.metric(
                "Safety Stock",
                f"{product['safety_stock']:,.0f}",
            )

        with col4:

            st.metric(
                "Risk Level",
                str(product["risk_level"]),
            )

        st.markdown("---")

        # ==================================================
        # LIVE FASTAPI SCORING SERVICE
        # ==================================================

        st.subheader("🤖 Live Scoring Service")

        if st.button(
            "🔍 Get Prediction",
            type="primary",
        ):

            try:

                response = requests.post(
                    "https://foresight-scoring-api-ob9y.onrender.com/predict",
                    json={
                        "sku_id": selected_sku
                    },
                    timeout=60,
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success(
                        "✅ Prediction received from FastAPI scoring service."
                    )

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.metric(
                            "30-Day Forecast",
                            f"{result['forecast_30d_demand']:,.0f}",
                        )

                    with col2:

                        st.metric(
                            "Stock on Hand",
                            f"{result['stock_on_hand']:,.0f}",
                        )

                    with col3:

                        st.metric(
                            "Risk Level",
                            result["risk_level"],
                        )

                    st.subheader(
                        "🎯 Recommended Action"
                    )

                    action = result[
                        "recommended_action"
                    ]

                    if action == "Reorder Now":

                        st.error(
                            f"🔴 {action}"
                        )

                    elif action == "Review Reorder":

                        st.warning(
                            f"🟡 {action}"
                        )

                    else:

                        st.success(
                            f"🟢 {action}"
                        )

                    st.subheader(
                        "📋 API Response"
                    )

                    st.json(result)

                elif response.status_code == 404:

                    st.warning(
                        f"SKU `{selected_sku}` was not found by the scoring service."
                    )

                else:

                    st.error(
                        f"Scoring service returned HTTP "
                        f"{response.status_code}"
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "❌ The deployed scoring service is unavailable. "
                    "Please try again in a few seconds."
                )

            except requests.exceptions.RequestException as error:

                st.error(
                    f"❌ Scoring service error: {error}"
                )

        st.markdown("---")

        # ==================================================
        # DEMAND & INVENTORY
        # ==================================================

        st.subheader("📈 Demand & Inventory")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Average Daily Demand",
                f"{product['avg_daily_demand']:,.2f}",
            )

            st.metric(
                "30-Day Forecast Demand",
                f"{product['forecast_30d_demand']:,.0f}",
            )

        with col2:

            st.metric(
                "Projected 30-Day Stock",
                f"{product['projected_stock_30d']:,.0f}",
            )

            st.metric(
                "Units at Risk",
                f"{product['units_at_risk']:,.0f}",
            )

        st.markdown("---")

        # ==================================================
        # RECOMMENDATION
        # ==================================================

        st.subheader("🎯 Recommended Action")

        action = product["recommended_action"]

        if action == "Reorder Now":

            st.error(
                "🔴 Reorder Now — projected inventory is at high risk."
            )

        elif action == "Review Reorder":

            st.warning(
                "🟡 Review Reorder — inventory is approaching the safety level."
            )

        else:

            st.success(
                "🟢 Monitor — inventory is currently healthy."
            )

        st.markdown("---")

        st.subheader(
            "📋 Product Inventory Record"
        )

        st.dataframe(
            product_df[
                [
                    "store_id",
                    "sku_id",
                    "stock_on_hand",
                    "reorder_point",
                    "safety_stock",
                    "avg_daily_demand",
                    "forecast_30d_demand",
                    "projected_stock_30d",
                    "risk_level",
                    "recommended_action",
                    "units_at_risk",
                ]
            ],
            width="stretch",
        )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;color:gray'>
    Project FORESIGHT | Developed by Aravind D
    </div>
    """,
    unsafe_allow_html=True,
)