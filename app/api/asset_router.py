from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.asset import Asset

from app.services.asset_service import (
    create_asset,
    get_all_assets,
    get_asset,
    update_asset,
    delete_asset,
)

asset_router = APIRouter(
    prefix="/assets",
    tags=["Assets"],
)


@asset_router.post("/")
def add_asset(
    asset: Asset,
    db: Session = Depends(get_db),
):
    return create_asset(asset, db)


@asset_router.get("/")
def get_assets(
    db: Session = Depends(get_db),
):
    return get_all_assets(db)


@asset_router.get("/{asset_id}")
def get_asset_by_id(
    asset_id: str,
    db: Session = Depends(get_db),
):
    return get_asset(asset_id, db)


@asset_router.put("/{asset_id}")
def edit_asset(
    asset_id: str,
    asset: Asset,
    db: Session = Depends(get_db),
):
    return update_asset(asset_id, asset, db)


@asset_router.delete("/{asset_id}")
def remove_asset(
    asset_id: str,
    db: Session = Depends(get_db),
):
    return delete_asset(asset_id, db)