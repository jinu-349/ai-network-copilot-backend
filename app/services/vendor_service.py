from sqlalchemy.orm import Session

from app.schemas.vendor import Vendor
from app.database.models.vendor import VendorDB
from app.database.models.store import StoreDB
from app.database.models.asset import AssetDB

from app.exceptions import (
    vendor_not_found,
    vendor_already_exists,
)


# -------------------------------
# Create Vendor
# -------------------------------

def create_vendor(vendor: Vendor, db: Session):

    existing_vendor = (
        db.query(VendorDB)
        .filter(VendorDB.vendor_id == vendor.vendor_id)
        .first()
    )

    if existing_vendor:
        vendor_already_exists(vendor.vendor_id)

    vendor_db = VendorDB(
        vendor_id=vendor.vendor_id,
        vendor_name=vendor.vendor_name,
        vendor_email=vendor.vendor_email,
        vendor_phone=vendor.vendor_phone,
        vendor_type=vendor.vendor_type,
        supported_states=vendor.supported_states,
        support_portal=vendor.support_portal,
        sla_hours=vendor.sla_hours,
        is_active=vendor.is_active,
        notes=vendor.notes,
        vendor_category=vendor.vendor_category,
    )

    db.add(vendor_db)
    db.commit()
    db.refresh(vendor_db)

    return {
        "message": "Vendor created successfully",
        "vendor": vendor_db,
    }


# -------------------------------
# Get All Vendors
# -------------------------------

def get_all_vendors(db: Session):

    return db.query(VendorDB).all()


# -------------------------------
# Get Vendor By ID
# -------------------------------

def get_vendor(vendor_id: str, db: Session):

    vendor = (
        db.query(VendorDB)
        .filter(VendorDB.vendor_id == vendor_id)
        .first()
    )

    if vendor is None:
        vendor_not_found(vendor_id)

    return vendor


# -------------------------------
# Update Vendor
# -------------------------------

def update_vendor(
    vendor_id: str,
    vendor: Vendor,
    db: Session,
):

    db_vendor = (
        db.query(VendorDB)
        .filter(VendorDB.vendor_id == vendor_id)
        .first()
    )

    if db_vendor is None:
        vendor_not_found(vendor_id)

    db_vendor.vendor_name = vendor.vendor_name
    db_vendor.vendor_email = vendor.vendor_email
    db_vendor.vendor_phone = vendor.vendor_phone
    db_vendor.vendor_type = vendor.vendor_type
    db_vendor.supported_states = vendor.supported_states
    db_vendor.support_portal = vendor.support_portal
    db_vendor.sla_hours = vendor.sla_hours
    db_vendor.is_active = vendor.is_active
    db_vendor.notes = vendor.notes
    db_vendor.vendor_category = vendor.vendor_category

    db.commit()
    db.refresh(db_vendor)

    return {
        "message": "Vendor updated successfully",
        "vendor": db_vendor,
    }


# -------------------------------
# Delete Vendor
# -------------------------------

def delete_vendor(
    vendor_id: str,
    db: Session,
):

    db_vendor = (
        db.query(VendorDB)
        .filter(VendorDB.vendor_id == vendor_id)
        .first()
    )

    if db_vendor is None:
        vendor_not_found(vendor_id)

    db.delete(db_vendor)
    db.commit()

    return {
        "message": f"Vendor '{vendor_id}' deleted successfully."
    }


# -------------------------------
# Get Vendor Stores
# -------------------------------

def get_vendor_stores(
    vendor_id: str,
    db: Session,
):

    get_vendor(vendor_id, db)

    return (
        db.query(StoreDB)
        .filter(StoreDB.vendor_id == vendor_id)
        .all()
    )


# -------------------------------
# Get Vendor Assets
# -------------------------------

def get_vendor_assets(
    vendor_id: str,
    db: Session,
):

    get_vendor(vendor_id, db)

    return (
        db.query(AssetDB)
        .filter(AssetDB.vendor_id == vendor_id)
        .all()
    )