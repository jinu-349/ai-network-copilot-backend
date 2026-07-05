import random

from app.database.database import SessionLocal

# Import all models so SQLAlchemy registers relationships
from app.database.models.store import StoreDB
from app.database.models.vendor import VendorDB
from app.database.models.incident import IncidentDB
from app.database.models.asset import AssetDB

db = SessionLocal()

asset_counter = 1

asset_templates = [
    ("SD-WAN Router", "MFG012", "Edge 620", 1),
    ("Meraki Switch", "MFG001", "MS120-24P", 2),
    ("Meraki AP", "MFG001", "MR46", 2),
    ("Meraki Camera", "MFG001", "MV22", 1),
    ("Desktop", "MFG013", "HP EliteDesk", 8),
    ("Optos", "MFG005", "Daytona", 1),
    ("Topcon", "MFG006", "KR-800", 1),
    ("Printer", "MFG007", "LaserJet Pro", 2),
    ("Scanner", "MFG008", "Xenon 1900", 1),
    ("VoIP Phone", "MFG010", "KX-HDV430", 8),
]

stores = db.query(StoreDB).all()

for store in stores:

    for asset_type, vendor_id, model, qty in asset_templates:

        for i in range(1, qty + 1):

            asset = AssetDB(
                asset_id=f"AST{asset_counter:06}",
                store_id=store.store_id,
                vendor_id=vendor_id,
                asset_type=asset_type,
                model=model,
                serial_number=f"SN{asset_counter:08}",
                hostname=f"{asset_type[:3].upper()}-{store.store_id}-{i}",
                ip_address=f"10.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}",
                status="Online",
                location="Store"
            )

            db.add(asset)
            asset_counter += 1

db.commit()

print(f"{asset_counter-1} assets inserted.")