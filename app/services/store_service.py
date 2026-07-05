from sqlalchemy.orm import Session

from app.schemas.store import Store
from app.database.models.store import StoreDB
from app.database.models.asset import AssetDB
from app.database.models.incident import IncidentDB

from app.exceptions import (
    store_not_found,
    store_already_exists,
)


# -------------------------------
# Create Store
# -------------------------------

def create_store(store: Store, db: Session):

    existing_store = (
        db.query(StoreDB)
        .filter(StoreDB.store_id == store.store_id)
        .first()
    )

    if existing_store:
        store_already_exists(store.store_id)

    db_store = StoreDB(
        store_id=store.store_id,
        store_name=store.store_name,
        address=store.address,
        city=store.city,
        state=store.state,
        zip_code=store.zip_code,
        contact_name=store.contact_name,
        contact_email=store.contact_email,
        contact_number=store.contact_number,
        vendor_id=store.vendor_id,
    )

    db.add(db_store)
    db.commit()
    db.refresh(db_store)

    return {
        "message": "Store created successfully",
        "store": db_store,
    }


# -------------------------------
# Get All Stores
# -------------------------------

def get_all_stores(db: Session):

    return db.query(StoreDB).all()


# -------------------------------
# Get Store By ID
# -------------------------------

def get_store(store_id: str, db: Session):

    store = (
        db.query(StoreDB)
        .filter(StoreDB.store_id == store_id)
        .first()
    )

    if store is None:
        store_not_found(store_id)

    return store


# -------------------------------
# Update Store
# -------------------------------

def update_store(
    store_id: str,
    store: Store,
    db: Session,
):

    db_store = (
        db.query(StoreDB)
        .filter(StoreDB.store_id == store_id)
        .first()
    )

    if db_store is None:
        store_not_found(store_id)

    db_store.store_name = store.store_name
    db_store.address = store.address
    db_store.city = store.city
    db_store.state = store.state
    db_store.zip_code = store.zip_code
    db_store.contact_name = store.contact_name
    db_store.contact_email = store.contact_email
    db_store.contact_number = store.contact_number
    db_store.vendor_id = store.vendor_id

    db.commit()
    db.refresh(db_store)

    return {
        "message": "Store updated successfully",
        "store": db_store,
    }


# -------------------------------
# Delete Store
# -------------------------------

def delete_store(
    store_id: str,
    db: Session,
):

    db_store = (
        db.query(StoreDB)
        .filter(StoreDB.store_id == store_id)
        .first()
    )

    if db_store is None:
        store_not_found(store_id)

    db.delete(db_store)
    db.commit()

    return {
        "message": f"Store '{store_id}' deleted successfully."
    }


# -------------------------------
# Get Store Assets
# -------------------------------

def get_store_assets(
    store_id: str,
    db: Session,
):

    get_store(store_id, db)

    return (
        db.query(AssetDB)
        .filter(AssetDB.store_id == store_id)
        .all()
    )


# -------------------------------
# Get Store Incidents
# -------------------------------

def get_store_incidents(
    store_id: str,
    db: Session,
):

    get_store(store_id, db)

    return (
        db.query(IncidentDB)
        .filter(IncidentDB.store_id == store_id)
        .all()
    )