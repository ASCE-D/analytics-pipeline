from fastapi import APIRouter, HTTPException, Query, Response
from typing import List
from pydantic import conint
import logging

from ..utils.db import run_query
from ..schemas import DimCustomer, DimProduct, DimCategory

router = APIRouter(prefix="/v1/dimensions", tags=["Dimensions"])
logger = logging.getLogger("analytics-api")


@router.get("/customers", response_model=List[DimCustomer])
async def get_dim_customers(
    limit: conint(gt=0, le=100) = Query(50),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc")
):
    valid_sort_fields = {"customer_id", "first_name", "last_name", "email", "created_at"}
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}")

    direction = "ASC" if sort_order.lower() == "asc" else "DESC"

    sql = f"""
        SELECT customer_id, first_name, last_name, email, phone_number, created_at
        FROM transformed.dim_customers
        ORDER BY {sort_by} {direction}
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)


@router.get("/products", response_model=List[DimProduct])
async def get_dim_products(
    limit: conint(gt=0, le=100) = Query(50),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc")
):
    valid_sort_fields = {"product_id", "product_name", "category_id", "price", "created_at"}
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}")

    direction = "ASC" if sort_order.lower() == "asc" else "DESC"

    sql = f"""
        SELECT p.product_id, p.product_name, p.category_id, c.category_name, p.price, p.created_at
        FROM transformed.dim_products p
        LEFT JOIN transformed.dim_categories c ON p.category_id = c.category_id
        ORDER BY p.{sort_by} {direction}
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)


@router.get("/categories", response_model=List[DimCategory])
async def get_dim_categories(
    limit: conint(gt=0, le=100) = Query(50),
    sort_by: str = Query("category_name"),
    sort_order: str = Query("asc")
):
    valid_sort_fields = {"category_id", "category_name"}
    if sort_by not in valid_sort_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {sort_by}")

    direction = "ASC" if sort_order.lower() == "asc" else "DESC"

    sql = f"""
        SELECT category_id, category_name
        FROM transformed.dim_categories
        ORDER BY {sort_by} {direction}
        LIMIT :limit
    """
    results = await run_query(sql, {"limit": limit})
    return results or Response(status_code=204)
