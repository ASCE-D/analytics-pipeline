from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DimCustomer(BaseModel):
    customer_id: int
    first_name: str
    last_name: str
    email: Optional[str]
    phone_number: Optional[str]
    created_at: datetime

class DimProduct(BaseModel):
    product_id: int
    product_name: str
    category_id: Optional[int]
    category_name: Optional[str]
    price: Optional[float]
    created_at: datetime

class DimCategory(BaseModel):
    category_id: int
    category_name: str

class FctOrder(BaseModel):
    order_detail_id: int
    order_id: int
    order_date: Optional[str]
    status: Optional[str]
    customer_id: Optional[int]
    product_id: Optional[int]
    quantity: Optional[int]
    unit_price: Optional[float]
    line_total: Optional[float]
    order_total: Optional[float]

class MonthlyRevenue(BaseModel):
    month: str
    total_revenue: float

class CustomerLifetimeValue(BaseModel):
    customer_id: int
    total_spent: float
    total_orders: int

class TopSellingProduct(BaseModel):
    product_id: int
    product_name: str
    total_quantity_sold: int
    total_revenue: float

class OrderStatusCount(BaseModel):
    status: str
    orders_count: int

class MonthlyNewCustomer(BaseModel):
    month: str
    new_customers: int
