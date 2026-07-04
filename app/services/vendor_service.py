from sqlalchemy.orm import Session

from app.schemas.vendor import Vendor
from app.database.models.vendor import VendorDB


def create_vendor(vendor: Vendor, db: Session):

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

    return vendor_db