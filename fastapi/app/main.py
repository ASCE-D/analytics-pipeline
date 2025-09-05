import os

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html

from .routers.dims_router import router as dims_router
from .routers.facts_router import router as facts_router
from .routers.kpis_router import router as kpis_router
from .routers.dbt_metadata import router as dbt_router
from .utils.logging import logger
from .utils.db import database


app = FastAPI(
    title="Analytics Data API",
    description="API exposing dimensional, fact, and KPI models from transformed schema",
    version="1.0.0",
    openapi_tags=[
        {"name": "Dimensions", "description": "Dimensional models endpoints"},
        {"name": "Facts", "description": "Fact models endpoints"},
        {"name": "KPIs", "description": "Key Performance Indicator endpoints"},
        {"name": "DBT", "description": "Endpoints for DBT metadata like status and execution time"},
    ],
    docs_url=None,
)

# Mount static files for Swagger
static_folder_path = os.path.join(os.path.dirname(__file__), 'static')
if os.path.exists(static_folder_path):
    app.mount("/app/static", StaticFiles(directory=static_folder_path), name="static")
    logger.info(f"Serving static files from: {static_folder_path}")
else:
    logger.warning(f"Static folder path {static_folder_path} does not exist.")

# Custom Swagger UI
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Analytics Data API Docs",
        swagger_js_url="/app/static/swagger-ui-bundle.js",
        swagger_css_url="/app/static/swagger-ui.css",
    )

# Register routers
app.include_router(dims_router)
app.include_router(facts_router)
app.include_router(kpis_router)
app.include_router(dbt_router)

@app.on_event("startup")
async def on_startup():
    logger.info("Connecting to database...")
    await database.connect()

@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Disconnecting from database...")
    await database.disconnect()
