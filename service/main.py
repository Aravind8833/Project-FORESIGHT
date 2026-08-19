from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.dashboard_data import get_inventory_risk


app = FastAPI(
    title="Project FORESIGHT Scoring Service",
    description="Forecast and inventory risk scoring API",
    version="1.0.0",
)


class SKURequest(BaseModel):
    sku_id: str = Field(..., description="SKU identifier")


class BatchRequest(BaseModel):
    sku_ids: List[str] = Field(..., min_length=1)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "Project FORESIGHT Scoring Service",
    }


def get_sku_result(sku_id: str, inventory_df):

    sku_df = inventory_df[
        inventory_df["sku_id"] == sku_id
    ]

    if sku_df.empty:
        return None

    row = sku_df.iloc[0]

    return {
        "sku_id": str(row["sku_id"]),
        "store_id": str(row["store_id"]),
        "stock_on_hand": float(row["stock_on_hand"]),
        "reorder_point": float(row["reorder_point"]),
        "safety_stock": float(row["safety_stock"]),
        "avg_daily_demand": float(row["avg_daily_demand"]),
        "forecast_30d_demand": float(row["forecast_30d_demand"]),
        "projected_stock_30d": float(row["projected_stock_30d"]),
        "risk_level": str(row["risk_level"]),
        "recommended_action": str(row["recommended_action"]),
        "units_at_risk": float(row["units_at_risk"]),
    }


@app.post("/predict")
def predict(request: SKURequest):

    sku_id = request.sku_id.strip()

    if not sku_id:
        raise HTTPException(
            status_code=400,
            detail="sku_id cannot be empty.",
        )

    inventory_df = get_inventory_risk()

    result = get_sku_result(
        sku_id,
        inventory_df,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail=f"SKU '{sku_id}' was not found.",
        )

    return result


@app.post("/predict/batch")
def predict_batch(request: BatchRequest):

    inventory_df = get_inventory_risk()

    results = []
    not_found = []

    for sku_id in request.sku_ids:

        cleaned_sku = sku_id.strip()

        if not cleaned_sku:
            continue

        result = get_sku_result(
            cleaned_sku,
            inventory_df,
        )

        if result is None:
            not_found.append(cleaned_sku)
        else:
            results.append(result)

    return {
        "results": results,
        "not_found": not_found,
        "count": len(results),
    }