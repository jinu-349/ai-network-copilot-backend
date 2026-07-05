import random

from app.database.database import SessionLocal

# Import all models to register SQLAlchemy relationships
from app.database.models.store import StoreDB
from app.database.models.vendor import VendorDB
from app.database.models.asset import AssetDB
from app.database.models.incident import IncidentDB

db = SessionLocal()

stores = db.query(StoreDB).all()

INCIDENT_TYPES = [

    ("Internet Slow", "Users reporting slow internet connectivity.", "P3", "Network Team"),
    ("Internet Down", "No internet connectivity at the store.", "P1", "Network Team"),
    ("Store Down", "Entire store has lost network connectivity.", "P1", "Network Team"),
    ("Website Crashing", "Business website intermittently crashes.", "P3", "Application Team"),
    ("Website Blocked", "Website inaccessible due to security policy.", "P3", "Security Team"),
    ("OTX Not Working", "Users unable to access OTX.", "P2", "Application Team"),
    ("Eyefinity Not Working", "Eyefinity application not loading.", "P2", "Application Team"),
    ("Eyefinity Login Failure", "Users unable to login to Eyefinity.", "P2", "Application Team"),
    ("iPads Slow", "Store iPads responding slowly.", "P3", "Desktop Support"),
    ("WiFi Slow", "Wireless performance degraded.", "P3", "Network Team"),
    ("Guest WiFi Down", "Guest wireless unavailable.", "P4", "Network Team"),
    ("Printer Offline", "Printer appears offline.", "P3", "Desktop Support"),
    ("Printer Not Connecting to WiFi", "Wireless printer cannot connect.", "P3", "Desktop Support"),
    ("Scanner Offline", "Barcode scanner disconnected.", "P3", "Desktop Support"),
    ("Desktop Crashing", "Desktop crashes frequently.", "P3", "Desktop Support"),
    ("Desktop Blue Screen", "Windows BSOD reported.", "P2", "Desktop Support"),
    ("Unable to Login", "Windows/domain login failing.", "P2", "Desktop Support"),
    ("Phone Not Working", "Desk phones cannot make calls.", "P2", "Voice Team"),
    ("Phone Line Issue", "Incoming calls failing.", "P2", "Voice Team"),
    ("Voicemail Issue", "Voicemail inaccessible.", "P3", "Voice Team"),
    ("8x8 Service Issue", "Phones unable to register.", "P2", "Voice Team"),
    ("Optos Not Working", "Optos device unavailable.", "P2", "Medical Devices"),
    ("Optos Image Upload Failure", "Unable to upload Optos images.", "P3", "Medical Devices"),
    ("Topcon Not Working", "Topcon device unavailable.", "P2", "Medical Devices"),
    ("Camera Offline", "Meraki camera offline.", "P3", "Network Team"),
    ("AP Offline", "Wireless access point offline.", "P2", "Network Team"),
    ("Switch Down", "Meraki switch unreachable.", "P1", "Network Team"),
    ("SD-WAN Router Offline", "VeloCloud router unreachable.", "P1", "Network Team"),
    ("WAN1 Down", "Primary ISP circuit down.", "P2", "ISP Team"),
    ("WAN2 Down", "Secondary ISP circuit down.", "P3", "ISP Team"),
    ("ISP Outage", "ISP outage impacting store.", "P1", "ISP Team"),
    ("High Latency", "Network latency above threshold.", "P3", "Network Team"),
    ("Packet Loss", "Packet loss detected.", "P2", "Network Team"),
    ("DNS Resolution Failure", "DNS lookup failing.", "P2", "Network Team"),
    ("DHCP Scope Exhausted", "Clients unable to obtain IP.", "P2", "Network Team"),
    ("Firewall Blocking Traffic", "Firewall denying required traffic.", "P2", "Security Team"),
    ("VPN Tunnel Down", "VPN tunnel unavailable.", "P2", "Network Team"),
    ("Certificate Expired", "SSL certificate expired.", "P3", "Security Team"),
    ("Zscaler Blocking Website", "Traffic blocked by Zscaler.", "P3", "Security Team"),
    ("Cisco ISE Authentication Failure", "802.1X authentication failing.", "P2", "Network Team"),
]

STATUSES = [
    "New",
    "In Progress",
    "Pending Vendor",
    "Resolved",
    "Closed"
]

CALLERS = [
    "Store Manager",
    "Assistant Manager",
    "Optician",
    "Sales Associate",
    "Cashier",
]

ENGINEERS = [
    "Alex Johnson",
    "David Miller",
    "Sarah Brown",
    "Emily Davis",
    "Chris Wilson",
    "Ryan Thomas",
    "Sophia Martin",
    "Michael Lee"
]

WORK_NOTES = [
    "Initial troubleshooting started.",
    "Logs collected from affected device.",
    "Issue under investigation.",
    "Vendor engaged for further analysis.",
    "Rebooted device and monitoring.",
    "Awaiting store confirmation.",
    "Issue resolved after configuration update.",
    "Circuit restored by ISP.",
    "Device replaced.",
    "Monitoring for stability."
]

for i in range(1, 1001):

    store = random.choice(stores)

    short_desc, desc, priority, group = random.choice(INCIDENT_TYPES)

    incident = IncidentDB(
    incident_number=f"INC{i:06}",
    store_id=store.store_id,
    caller=random.choice(CALLERS),
    short_description=short_desc,
    description=desc,
    work_notes=random.choice(WORK_NOTES),
    priority=priority,
    status=random.choice(STATUSES),
    assignment_group=group,
    assigned_to=random.choice(ENGINEERS),
)
    db.add(incident)

db.commit()

print("1000 incidents seeded successfully.")