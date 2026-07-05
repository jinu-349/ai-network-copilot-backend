from fastapi import FastAPI
from app.api.incident_router import incident_router
from app.api.store_router import store_router
from app.api.vendor_router import vendor_router
from app.ai.routers.ai_router import ai_router
from app.config.settings import settings
from app.database.database import create_tables
from app.database.models import store,incident,vendor,asset
from app.api.asset_router import asset_router
from app.api.dashboard_router import dashboard_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
create_tables()
app.include_router(incident_router)
app.include_router(store_router)
app.include_router(vendor_router)
app.include_router(ai_router)
app.include_router(asset_router)
app.include_router(dashboard_router)

@app.get("/")
def home():
    return("AI Network Copilot is running")



