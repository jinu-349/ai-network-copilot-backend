from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class AssetDB(Base):
    __tablename__ = "assets"

    asset_id: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    store_id: Mapped[str] = mapped_column(
        ForeignKey("stores.store_id")
    )

    asset_type: Mapped[str] = mapped_column(
        String(50)
    )

    vendor_id: Mapped[str] = mapped_column(
    ForeignKey("vendors.vendor_id")
)
    model: Mapped[str] = mapped_column(
        String(100)
    )

    serial_number: Mapped[str] = mapped_column(
        String(100)
    )

    hostname: Mapped[str] = mapped_column(
        String(100)
    )

    ip_address: Mapped[str] = mapped_column(
        String(20)
    )

    status: Mapped[str] = mapped_column(
        String(20)
    )

    location: Mapped[str] = mapped_column(
        String(100)
    )

    store = relationship(
        "StoreDB",
        back_populates="assets"
    )
    vendor = relationship(
    "VendorDB",
    back_populates="assets"
)