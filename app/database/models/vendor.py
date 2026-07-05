from sqlalchemy import String, Integer, Boolean, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship

from app.database.database import Base


class VendorDB(Base):
    __tablename__ = "vendors"
    stores = relationship(
    "StoreDB",
    back_populates="vendor"
)
    vendor_id: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )
    assets = relationship(
    "AssetDB",
    back_populates="vendor"
)
    vendor_name: Mapped[str] = mapped_column(
        String(100)
    )

    vendor_email: Mapped[str] = mapped_column(
        String(100)
    )

    vendor_phone: Mapped[str] = mapped_column(
        String(20)
    )

    vendor_type: Mapped[str] = mapped_column(
        String(50)
    )

    supported_states: Mapped[str] = mapped_column(
        String(200)
    )

    support_portal: Mapped[str] = mapped_column(
        String(200)
    )

    sla_hours: Mapped[int] = mapped_column(
        Integer
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    notes: Mapped[str] = mapped_column(
        Text
    )

    vendor_category: Mapped[str] = mapped_column(
    String(50)
   )