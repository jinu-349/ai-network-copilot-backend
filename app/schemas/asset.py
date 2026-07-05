from pydantic import BaseModel


class Asset(BaseModel):
    asset_id: str
    store_id: str
    asset_type: str
    vendor_id: str
    model: str
    serial_number: str
    hostname: str
    ip_address: str
    status: str
    location: str