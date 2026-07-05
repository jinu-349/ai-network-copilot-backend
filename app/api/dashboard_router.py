from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.dashboard_service import get_dashboard

dashboard_router = APIRouter()


@dashboard_router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db)
):
    return get_dashboard(db)