from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.vendor import Vendor

from app.services.vendor_service import (
    create_vendor,
    get_all_vendors,
    get_vendor,
    update_vendor,
    delete_vendor,
    get_vendor_stores,
    get_vendor_assets,
)

vendor_router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"],
)


@vendor_router.post("/")
def add_vendor(
    vendor: Vendor,
    db: Session = Depends(get_db),
):
    return create_vendor(vendor, db)


@vendor_router.get("/")
def get_vendors(
    db: Session = Depends(get_db),
):
    return get_all_vendors(db)


@vendor_router.get("/{vendor_id}")
def get_vendor_by_id(
    vendor_id: str,
    db: Session = Depends(get_db),
):
    return get_vendor(vendor_id, db)


@vendor_router.put("/{vendor_id}")
def edit_vendor(
    vendor_id: str,
    vendor: Vendor,
    db: Session = Depends(get_db),
):
    return update_vendor(vendor_id, vendor, db)


@vendor_router.delete("/{vendor_id}")
def remove_vendor(
    vendor_id: str,
    db: Session = Depends(get_db),
):
    return delete_vendor(vendor_id, db)


@vendor_router.get("/{vendor_id}/stores")
def vendor_stores(
    vendor_id: str,
    db: Session = Depends(get_db),
):
    return get_vendor_stores(vendor_id, db)


@vendor_router.get("/{vendor_id}/assets")
def vendor_assets(
    vendor_id: str,
    db: Session = Depends(get_db),
):
    return get_vendor_assets(vendor_id, db)