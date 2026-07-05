from fastapi import HTTPException


# ---------- Not Found ----------

def store_not_found(store_id: str):
    raise HTTPException(
        status_code=404,
        detail=f"Store '{store_id}' not found."
    )


def incident_not_found(incident_number: str):
    raise HTTPException(
        status_code=404,
        detail=f"Incident '{incident_number}' not found."
    )


def vendor_not_found(vendor_id: str):
    raise HTTPException(
        status_code=404,
        detail=f"Vendor '{vendor_id}' not found."
    )


def asset_not_found(asset_id: str):
    raise HTTPException(
        status_code=404,
        detail=f"Asset '{asset_id}' not found."
    )


# ---------- Already Exists ----------

def store_already_exists(store_id: str):
    raise HTTPException(
        status_code=400,
        detail=f"Store '{store_id}' already exists."
    )


def incident_already_exists(incident_number: str):
    raise HTTPException(
        status_code=400,
        detail=f"Incident '{incident_number}' already exists."
    )


def vendor_already_exists(vendor_id: str):
    raise HTTPException(
        status_code=400,
        detail=f"Vendor '{vendor_id}' already exists."
    )


def asset_already_exists(asset_id: str):
    raise HTTPException(
        status_code=400,
        detail=f"Asset '{asset_id}' already exists."
    )