from decimal import Decimal

from sqlalchemy import BigInteger, CheckConstraint, Identity, Numeric, text, true
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class PackageEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "packages"
    __table_args__ = (
        CheckConstraint("duration_minutes > 0", name="duration_positive"),
        CheckConstraint("min_deliverable_images >= 0", name="deliverables_non_negative"),
    )

    package_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    name: Mapped[str]
    description: Mapped[str | None]
    session_type: Mapped[str]
    duration_minutes: Mapped[int]
    min_deliverable_images: Mapped[int]
    price: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    # Upper end of a displayed range; price is the starting at value.
    price_max: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    # Bullet list shown on the pricing page.
    features: Mapped[list[str]] = mapped_column(JSONB, server_default=text("'[]'::jsonb"))
    # Photo shown beside the package, relative to the frontend's public images folder.
    image: Mapped[str | None]
    sort_order: Mapped[int] = mapped_column(server_default="0")
    is_active: Mapped[bool] = mapped_column(server_default=true())

    sessions: Mapped[list["PhotoSessionEntity"]] = relationship(back_populates="package")
