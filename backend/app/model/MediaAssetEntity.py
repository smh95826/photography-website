from datetime import datetime

from sqlalchemy import BigInteger, CheckConstraint, Identity
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity, TimestampAddIn


class MediaAssetEntity(TimestampAddIn, BaseEntity):
    """Reference to a file stored in Cloudinary. Store public_ids, build URLs at render time."""

    __tablename__ = "media_assets"
    __table_args__ = (
        CheckConstraint(
            "delivery_type IN ('upload','authenticated')", name="delivery_type_valid"
        ),
        CheckConstraint(
            "owner_type IN ('gallery','site','portfolio','blog')",
            name="owner_type_valid",
        ),
    )

    media_asset_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    cloudinary_asset_id: Mapped[str] = mapped_column(unique=True)
    cloudinary_public_id: Mapped[str] = mapped_column(unique=True)
    resource_type: Mapped[str] = mapped_column(server_default="image")
    delivery_type: Mapped[str] = mapped_column(server_default="upload")
    # Only the owner may delete an asset; client gallery assets are never shared.
    owner_type: Mapped[str]
    file_name: Mapped[str | None]
    file_format: Mapped[str | None]
    width_px: Mapped[int | None]
    height_px: Mapped[int | None]
    img_size_bytes: Mapped[int | None] = mapped_column(BigInteger)
    alt_text: Mapped[str | None]
    title: Mapped[str | None]
    # Set when the Cloudinary delete is requested/confirmed; purge_error records a failed attempt.
    deleted_at: Mapped[datetime | None]
    purge_error: Mapped[str | None]
