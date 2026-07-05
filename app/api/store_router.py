from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.store import Store

from app.services.store_service import (
    create_store,
    get_all_stores,
    get_store,
    update_store,
    delete_store,
    get_store_assets,
    get_store_incidents,
)

store_router = APIRouter(
    prefix="/stores",
    tags=["Stores"],
)


@store_router.post("/")
def add_store(
    store: Store,
    db: Session = Depends(get_db),
):
    return create_store(store, db)


@store_router.get("/")
def get_stores(
    db: Session = Depends(get_db),
):
    return get_all_stores(db)


@store_router.get("/{store_id}")
def get_store_by_id(
    store_id: str,
    db: Session = Depends(get_db),
):
    return get_store(store_id, db)


@store_router.put("/{store_id}")
def edit_store(
    store_id: str,
    store: Store,
    db: Session = Depends(get_db),
):
    return update_store(store_id, store, db)


@store_router.delete("/{store_id}")
def remove_store(
    store_id: str,
    db: Session = Depends(get_db),
):
    return delete_store(store_id, db)


@store_router.get("/{store_id}/assets")
def store_assets(
    store_id: str,
    db: Session = Depends(get_db),
):
    return get_store_assets(store_id, db)


@store_router.get("/{store_id}/incidents")
def store_incidents(
    store_id: str,
    db: Session = Depends(get_db),
):
    return get_store_incidents(store_id, db)