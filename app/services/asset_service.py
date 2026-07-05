from sqlalchemy.orm import Session

from app.schemas.asset import Asset
from app.database.models.asset import AssetDB

from app.exceptions import (
    asset_not_found,
    asset_already_exists,
)


# -------------------------------
# Create Asset
# -------------------------------

def create_asset(asset: Asset, db: Session):

    existing_asset = (
        db.query(AssetDB)
        .filter(AssetDB.asset_id == asset.asset_id)
        .first()
    )

    if existing_asset:
        asset_already_exists(asset.asset_id)

    asset_db = AssetDB(
        asset_id=asset.asset_id,
        store_id=asset.store_id,
        vendor_id=asset.vendor_id,
        asset_type=asset.asset_type,
        model=asset.model,
        serial_number=asset.serial_number,
        hostname=asset.hostname,
        ip_address=asset.ip_address,
        status=asset.status,
        location=asset.location,
    )

    db.add(asset_db)
    db.commit()
    db.refresh(asset_db)

    return {
        "message": "Asset created successfully",
        "asset": asset_db,
    }


# -------------------------------
# Get All Assets
# -------------------------------

def get_all_assets(db: Session):

    return db.query(AssetDB).all()


# -------------------------------
# Get Asset By ID
# -------------------------------

def get_asset(
    asset_id: str,
    db: Session,
):

    asset = (
        db.query(AssetDB)
        .filter(AssetDB.asset_id == asset_id)
        .first()
    )

    if asset is None:
        asset_not_found(asset_id)

    return asset


# -------------------------------
# Update Asset
# -------------------------------

def update_asset(
    asset_id: str,
    asset: Asset,
    db: Session,
):

    db_asset = (
        db.query(AssetDB)
        .filter(AssetDB.asset_id == asset_id)
        .first()
    )

    if db_asset is None:
        asset_not_found(asset_id)

    db_asset.store_id = asset.store_id
    db_asset.vendor_id = asset.vendor_id
    db_asset.asset_type = asset.asset_type
    db_asset.model = asset.model
    db_asset.serial_number = asset.serial_number
    db_asset.hostname = asset.hostname
    db_asset.ip_address = asset.ip_address
    db_asset.status = asset.status
    db_asset.location = asset.location

    db.commit()
    db.refresh(db_asset)

    return {
        "message": "Asset updated successfully",
        "asset": db_asset,
    }


# -------------------------------
# Delete Asset
# -------------------------------

def delete_asset(
    asset_id: str,
    db: Session,
):

    db_asset = (
        db.query(AssetDB)
        .filter(AssetDB.asset_id == asset_id)
        .first()
    )

    if db_asset is None:
        asset_not_found(asset_id)

    db.delete(db_asset)
    db.commit()

    return {
        "message": f"Asset '{asset_id}' deleted successfully."
    }