from fastapi import APIRouter, HTTPException, Query, Response
from typing import List
from pydantic import conint
import logging

from ..utils.db import run_query
from ..schemas import FctOrder

router = APIRouter(prefix="/v1/facts", tags=["Facts"])
logger = logging.getLogger("analytics-api")


@router.get("/orders", response_model=List[FctOrder])
async def get_fct_orders(
    limit: conint(gt=0, le=100) = Query(50),
    sort_by: str = Query("order_date"),
    sort_order: str = Query("desc")
):
    valid_sort_fields = {
        "order_detail_id", "order_id", "order_date", "status", "customer_id",
        "product_id", "quantity", "unit_price", "line_total", "order_total"
    }
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}")

    direction = "ASC" if sort_order.lower() == "asc" else "DESC"

    sql = f"""
        SELECT order_detail_id, order_id, order_date::text, status, customer_id, product_id,
               quantity, unit_price, line_total, order_total
        FROM transformed.fct_orders
        ORDER BY {sort_by} {direction}
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)
