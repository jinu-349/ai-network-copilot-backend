from sqlalchemy.orm import Session

from app.schemas.incident import Incident
from app.database.models.incident import IncidentDB

from app.exceptions import (
    incident_already_exists,
    incident_not_found,
)


def create_incident(incident: Incident, db: Session):

    existing_incident = (
        db.query(IncidentDB)
        .filter(
            IncidentDB.incident_number == incident.incident_number
        )
        .first()
    )

    if existing_incident:
        incident_already_exists(incident.incident_number)

    db_incident = IncidentDB(
        incident_number=incident.incident_number,
        store_id=incident.store_id,
        caller=incident.caller,
        short_description=incident.short_description,
        description=incident.description,
        work_notes=incident.work_notes,
        priority=incident.priority,
        assignment_group=incident.assignment_group,
        assigned_to=incident.assigned_to,
    )

    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)

    return {
        "message": "Incident created successfully",
        "incident": db_incident,
    }


def get_all_incidents(db: Session):

    return db.query(IncidentDB).all()


def get_incident(
    incident_number: str,
    db: Session,
):

    incident = (
        db.query(IncidentDB)
        .filter(
            IncidentDB.incident_number == incident_number
        )
        .first()
    )

    if incident is None:
        incident_not_found(incident_number)

    return incident


def update_incident(
    incident_number: str,
    incident: Incident,
    db: Session,
):

    db_incident = (
        db.query(IncidentDB)
        .filter(
            IncidentDB.incident_number == incident_number
        )
        .first()
    )

    if db_incident is None:
        incident_not_found(incident_number)

    db_incident.store_id = incident.store_id
    db_incident.caller = incident.caller
    db_incident.short_description = incident.short_description
    db_incident.description = incident.description
    db_incident.work_notes = incident.work_notes
    db_incident.priority = incident.priority
    db_incident.status = incident.status
    db_incident.assignment_group = incident.assignment_group
    db_incident.assigned_to = incident.assigned_to

    db.commit()
    db.refresh(db_incident)

    return {
        "message": "Incident updated successfully",
        "incident": db_incident,
    }


def delete_incident(
    incident_number: str,
    db: Session,
):

    db_incident = (
        db.query(IncidentDB)
        .filter(
            IncidentDB.incident_number == incident_number
        )
        .first()
    )

    if db_incident is None:
        incident_not_found(incident_number)

    db.delete(db_incident)
    db.commit()

    return {
        "message": f"Incident '{incident_number}' deleted successfully."
    }