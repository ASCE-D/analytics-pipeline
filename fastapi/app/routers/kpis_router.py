from fastapi import APIRouter, Query, Response
from typing import List
from pydantic import conint
import logging

from ..utils.db import run_query
from ..schemas import (MonthlyRevenue, CustomerLifetimeValue, TopSellingProduct,
                       OrderStatusCount, MonthlyNewCustomer)

router = APIRouter(prefix="/v1/kpis", tags=["KPIs"])
logger = logging.getLogger("analytics-api")


@router.get("/monthly_revenue", response_model=List[MonthlyRevenue])
async def get_monthly_revenue(months_back: conint(gt=0, le=36) = Query(12)):
    sql = """
        SELECT month::text, total_revenue
        FROM transformed.monthly_revenue
        ORDER BY month DESC
        LIMIT :months_back
    """
    results = await run_query(sql, {"months_back": months_back})
    return results or Response(status_code=204)


@router.get("/customer_lifetime_value", response_model=List[CustomerLifetimeValue])
async def get_customer_lifetime_value(limit: conint(gt=0, le=100) = Query(50)):
    sql = """
        SELECT customer_id, total_spent, total_orders
        FROM transformed.customer_lifetime_value
        ORDER BY total_spent DESC
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)


@router.get("/top_selling_products", response_model=List[TopSellingProduct])
async def get_top_selling_products(limit: conint(gt=0, le=50) = Query(10)):
    sql = """
        SELECT product_id, product_name, total_quantity_sold, total_revenue
        FROM transformed.top_selling_products
        ORDER BY total_quantity_sold DESC
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)


@router.get("/order_status_counts", response_model=List[OrderStatusCount])
async def get_order_status_counts():
    sql = """
        SELECT status, orders_count
        FROM transformed.order_status_count
        ORDER BY orders_count DESC
    """
    results = await run_query(sql)
    return results or Response(status_code=204)


@router.get("/monthly_new_customers", response_model=List[MonthlyNewCustomer])
async def get_monthly_new_customers(months_back: conint(gt=0, le=36) = Query(12)):
    sql = """
        SELECT month::text, new_customers
        FROM transformed.montly_new_customer
        ORDER BY month DESC
        LIMIT :months_back
    """
    results = await run_query(sql, {"months_back": months_back})
    return results or Response(status_code=204)
