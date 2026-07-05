import random


from app.database.database import SessionLocal
from app.database.models.store import StoreDB
from app.database.models.vendor import VendorDB
from app.database.models.incident import IncidentDB
from app.database.models.asset import AssetDB
db = SessionLocal()

states = [
    ("Texas", "Dallas", "ISP001"),
    ("Texas", "Houston", "ISP003"),
    ("Florida", "Miami", "ISP002"),
    ("Florida", "Orlando", "ISP001"),
    ("Georgia", "Atlanta", "ISP003"),
    ("California", "Los Angeles", "ISP002"),
    ("California", "San Diego", "ISP002"),
    ("Washington", "Seattle", "ISP002"),
    ("Ohio", "Columbus", "ISP001"),
    ("Arkansas", "Little Rock", "ISP006"),
]

for i in range(1, 101):

    state, city, vendor_id = random.choice(states)

    store = StoreDB(
    store_id=f"LC{i:04}",          # LC0001, LC0002...
    store_name=f"{city} Vision Center",
    address=f"{100+i} Main Street",
    city=city,
    state=state,
    zip_code=str(75000+i),
    contact_name=f"Manager {i}",
    contact_email=f"manager{i}@visioncenter.com",
    contact_number=f"555000{i:04}",
    vendor_id=vendor_id,
)

    existing = db.query(StoreDB).filter(
        StoreDB.store_id == store.store_id
    ).first()

    if not existing:
        db.add(store)

db.commit()

print("100 stores seeded successfully.")