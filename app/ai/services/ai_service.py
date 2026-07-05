from sqlalchemy.orm import Session

from app.ai.prompts.incident_prompt import build_incident_prompt
from app.ai.client.openai_client import client

from app.database.models.incident import IncidentDB
from app.database.models.asset import AssetDB


def analyze_incident(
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
        return {
            "message": "Incident not found"
        }

    # Related data
    store = incident.store
    vendor = store.vendor

    assets = (
        db.query(AssetDB)
        .filter(
            AssetDB.store_id == store.store_id
        )
        .all()
    )

    recent_incidents = (
        db.query(IncidentDB)
        .filter(
            IncidentDB.store_id == store.store_id,
            IncidentDB.incident_number != incident.incident_number
        )
        .order_by(
            IncidentDB.created_at.desc()
        )
        .limit(5)
        .all()
    )

    prompt = build_incident_prompt(
        incident,
        store,
        vendor,
        assets,
        recent_incidents
    )

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    return {
    "incident_number": incident.incident_number,
    "store_id": store.store_id,
    "store_name": store.store_name,
    "vendor": vendor.vendor_name,
    "analysis": response.output_text.replace("\\n", "\n")
}