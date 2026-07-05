from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.incident import Incident

from app.services.incident_service import (
    create_incident,
    get_all_incidents,
    get_incident,
    update_incident,
    delete_incident,
)

from app.ai.services.ai_service import analyze_incident

incident_router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


# -------------------------------
# Create Incident
# -------------------------------

@incident_router.post("/")
def add_incident(
    incident: Incident,
    db: Session = Depends(get_db),
):
    return create_incident(incident, db)


# -------------------------------
# Get All Incidents
# -------------------------------

@incident_router.get("/")
def get_incidents(
    db: Session = Depends(get_db),
):
    return get_all_incidents(db)


# -------------------------------
# Get Incident By ID
# -------------------------------

@incident_router.get("/{incident_number}")
def get_incident_by_id(
    incident_number: str,
    db: Session = Depends(get_db),
):
    return get_incident(incident_number, db)


# -------------------------------
# Update Incident
# -------------------------------

@incident_router.put("/{incident_number}")
def edit_incident(
    incident_number: str,
    incident: Incident,
    db: Session = Depends(get_db),
):
    return update_incident(
        incident_number,
        incident,
        db,
    )


# -------------------------------
# Delete Incident
# -------------------------------

@incident_router.delete("/{incident_number}")
def remove_incident(
    incident_number: str,
    db: Session = Depends(get_db),
):
    return delete_incident(
        incident_number,
        db,
    )


# -------------------------------
# AI Analysis
# -------------------------------

@incident_router.post("/{incident_number}/analyze")
def ai_analysis(
    incident_number: str,
    db: Session = Depends(get_db),
):
    return analyze_incident(
        incident_number,
        db,
    )