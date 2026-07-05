from sqlalchemy.orm import Session

from app.database.models.store import StoreDB
from app.database.models.vendor import VendorDB
from app.database.models.asset import AssetDB
from app.database.models.incident import IncidentDB


def get_dashboard(db: Session):

    return {
        "stores": db.query(StoreDB).count(),
        "vendors": db.query(VendorDB).count(),
        "assets": db.query(AssetDB).count(),
        "incidents": db.query(IncidentDB).count(),

        "open_incidents":
            db.query(IncidentDB).filter(
                IncidentDB.status.in_(["New", "In Progress", "Pending Vendor"])
            ).count(),

        "resolved_incidents":
            db.query(IncidentDB).filter(
                IncidentDB.status.in_(["Resolved", "Closed"])
            ).count(),

        "critical_incidents":
            db.query(IncidentDB).filter(
                IncidentDB.priority == "P1"
            ).count()
    }