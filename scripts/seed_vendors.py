from app.database.database import SessionLocal
from app.database.models.vendor import VendorDB


db = SessionLocal()


vendors = [

    # ---------------- ISP ----------------

    VendorDB(
        vendor_id="ISP001",
        vendor_name="Spectrum",
        vendor_type="ISP",
        vendor_category="Internet",
        vendor_email="support@spectrum.com",
        vendor_phone="800-892-4357",
        supported_states="TX,FL,OH",
        support_portal="https://enterprise.spectrum.com",
        sla_hours=4,
        is_active=True,
        notes="Primary ISP for many retail stores."
    ),

    VendorDB(
        vendor_id="ISP002",
        vendor_name="Comcast",
        vendor_type="ISP",
        vendor_category="Internet",
        vendor_email="businesssupport@comcast.com",
        vendor_phone="800-391-3000",
        supported_states="CA,WA,OR",
        support_portal="https://business.comcast.com",
        sla_hours=4,
        is_active=True,
        notes="Business Internet Provider."
    ),

    VendorDB(
        vendor_id="ISP003",
        vendor_name="AT&T",
        vendor_type="ISP",
        vendor_category="Internet",
        vendor_email="businesssupport@att.com",
        vendor_phone="800-321-2000",
        supported_states="TX,GA",
        support_portal="https://business.att.com",
        sla_hours=4,
        is_active=True,
        notes="Fiber and MPLS provider."
    ),

    VendorDB(
        vendor_id="ISP004",
        vendor_name="Verizon Wireless",
        vendor_type="ISP",
        vendor_category="Cellular Backup",
        vendor_email="support@verizon.com",
        vendor_phone="800-922-0204",
        supported_states="ALL",
        support_portal="https://business.verizon.com",
        sla_hours=8,
        is_active=True,
        notes="LTE backup connectivity."
    ),

    VendorDB(
        vendor_id="ISP005",
        vendor_name="T-Mobile",
        vendor_type="ISP",
        vendor_category="Cellular Backup",
        vendor_email="business@t-mobile.com",
        vendor_phone="800-375-1126",
        supported_states="ALL",
        support_portal="https://www.t-mobile.com/business",
        sla_hours=8,
        is_active=True,
        notes="Wireless backup ISP."
    ),

    VendorDB(
        vendor_id="ISP006",
        vendor_name="Windstream",
        vendor_type="ISP",
        vendor_category="Internet",
        vendor_email="support@windstream.com",
        vendor_phone="800-347-1991",
        supported_states="AR,GA",
        support_portal="https://www.windstreamenterprise.com",
        sla_hours=24,
        is_active=True,
        notes="Regional ISP."
    ),

    VendorDB(
        vendor_id="ISP007",
        vendor_name="Lumen",
        vendor_type="ISP",
        vendor_category="Internet/MPLS",
        vendor_email="support@lumen.com",
        vendor_phone="877-453-8353",
        supported_states="ALL",
        support_portal="https://www.lumen.com",
        sla_hours=24,
        is_active=True,
        notes="Enterprise WAN provider."
    ),
    # ---------- FIELD SERVICE ----------

    VendorDB(
        vendor_id="FSV001",
        vendor_name="Wachter",
        vendor_type="FIELD_SERVICE",
        vendor_category="Onsite Support",
        vendor_email="support@wachter.com",
        vendor_phone="800-000-0001",
        supported_states="ALL",
        support_portal="https://www.wachter.com",
        sla_hours=8,
        is_active=True,
        notes="Onsite dispatch vendor."
    ),

    VendorDB(
        vendor_id="FSV002",
        vendor_name="NCR",
        vendor_type="FIELD_SERVICE",
        vendor_category="Onsite Support",
        vendor_email="support@ncr.com",
        vendor_phone="800-000-0002",
        supported_states="ALL",
        support_portal="https://www.ncr.com",
        sla_hours=24,
        is_active=True,
        notes="Field support."
    ),

    VendorDB(
        vendor_id="FSV003",
        vendor_name="World Wide Technology",
        vendor_type="FIELD_SERVICE",
        vendor_category="Onsite Support",
        vendor_email="support@wwt.com",
        vendor_phone="800-000-0003",
        supported_states="ALL",
        support_portal="https://www.wwt.com",
        sla_hours=24,
        is_active=True,
        notes="Field engineering."
    ),

    # ---------- MANUFACTURERS ----------

    VendorDB(
        vendor_id="MFG001",
        vendor_name="Meraki",
        vendor_type="MANUFACTURER",
        vendor_category="Network Equipment",
        vendor_email="support@meraki.com",
        vendor_phone="800-000-1001",
        supported_states="ALL",
        support_portal="https://dashboard.meraki.com",
        sla_hours=24,
        is_active=True,
        notes="AP, Switch, Camera."
    ),

    VendorDB(
        vendor_id="MFG002",
        vendor_name="Cisco",
        vendor_type="MANUFACTURER",
        vendor_category="Network Equipment",
        vendor_email="support@cisco.com",
        vendor_phone="800-000-1002",
        supported_states="ALL",
        support_portal="https://www.cisco.com",
        sla_hours=24,
        is_active=True,
        notes="Routing and switching."
    ),

    VendorDB(
        vendor_id="MFG003",
        vendor_name="Palo Alto",
        vendor_type="MANUFACTURER",
        vendor_category="Firewall",
        vendor_email="support@paloaltonetworks.com",
        vendor_phone="800-000-1003",
        supported_states="ALL",
        support_portal="https://support.paloaltonetworks.com",
        sla_hours=24,
        is_active=True,
        notes="Firewall support."
    ),

    VendorDB(
        vendor_id="MFG004",
        vendor_name="Fortinet",
        vendor_type="MANUFACTURER",
        vendor_category="Firewall",
        vendor_email="support@fortinet.com",
        vendor_phone="800-000-1004",
        supported_states="ALL",
        support_portal="https://support.fortinet.com",
        sla_hours=24,
        is_active=True,
        notes="Firewall support."
    ),

    VendorDB(
        vendor_id="MFG005",
        vendor_name="Optos",
        vendor_type="MANUFACTURER",
        vendor_category="Medical Device",
        vendor_email="support@optos.com",
        vendor_phone="800-000-1005",
        supported_states="ALL",
        support_portal="https://www.optos.com",
        sla_hours=24,
        is_active=True,
        notes="Retinal imaging."
    ),

    VendorDB(
        vendor_id="MFG006",
        vendor_name="Topcon",
        vendor_type="MANUFACTURER",
        vendor_category="Medical Device",
        vendor_email="support@topcon.com",
        vendor_phone="800-000-1006",
        supported_states="ALL",
        support_portal="https://global.topcon.com",
        sla_hours=24,
        is_active=True,
        notes="Eye diagnostic devices."
    ),

    VendorDB(
        vendor_id="MFG007",
        vendor_name="HP",
        vendor_type="MANUFACTURER",
        vendor_category="Printer",
        vendor_email="support@hp.com",
        vendor_phone="800-000-1007",
        supported_states="ALL",
        support_portal="https://support.hp.com",
        sla_hours=24,
        is_active=True,
        notes="Printers."
    ),

    VendorDB(
        vendor_id="MFG008",
        vendor_name="Honeywell",
        vendor_type="MANUFACTURER",
        vendor_category="Scanner",
        vendor_email="support@honeywell.com",
        vendor_phone="800-000-1008",
        supported_states="ALL",
        support_portal="https://sps.honeywell.com",
        sla_hours=24,
        is_active=True,
        notes="Barcode scanners."
    ),

    VendorDB(
        vendor_id="MFG009",
        vendor_name="Panasonic",
        vendor_type="MANUFACTURER",
        vendor_category="VoIP Phone",
        vendor_email="support@panasonic.com",
        vendor_phone="800-000-1009",
        supported_states="ALL",
        support_portal="https://business.panasonic.com",
        sla_hours=24,
        is_active=True,
        notes="VoIP phones."
    ),

    VendorDB(
        vendor_id="MFG010",
        vendor_name="Yealink",
        vendor_type="MANUFACTURER",
        vendor_category="VoIP Phone",
        vendor_email="support@yealink.com",
        vendor_phone="800-000-1010",
        supported_states="ALL",
        support_portal="https://support.yealink.com",
        sla_hours=24,
        is_active=True,
        notes="VoIP phones."
    ),

    VendorDB(
        vendor_id="MFG011",
        vendor_name="Poly",
        vendor_type="MANUFACTURER",
        vendor_category="VoIP Phone",
        vendor_email="support@poly.com",
        vendor_phone="800-000-1011",
        supported_states="ALL",
        support_portal="https://www.hp.com/poly",
        sla_hours=24,
        is_active=True,
        notes="VoIP phones."
    ),

]

def seed_vendors():

    for vendor in vendors:

        existing = db.query(VendorDB).filter(
            VendorDB.vendor_id == vendor.vendor_id
        ).first()

        if existing:
            print(f"{vendor.vendor_name} already exists.")
            continue

        db.add(vendor)

    db.commit()

    print("Vendor seeding completed successfully.")


if __name__ == "__main__":
    seed_vendors()