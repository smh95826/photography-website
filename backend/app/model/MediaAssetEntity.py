from datetime import datetime
from sqlalchemy import BigInteger, Identity
from sqlalchemy.orm import Mapped, mapped_column
from .BaseEntity import BaseEntity, TimestampAddIn


class MediaAssetEntity(TimestampAddIn, BaseEntity):
    """A client gallery photo stored in a private Cloudflare R2 bucket. Store keys, build presigned URLs at request time.

    Site, portfolio and blog images are plain files in the frontend repo and are not tracked here.
    """
    __tablename__ = "media_assets"

    media_asset_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    # R2 object keys. The thumbnail is generated locally and uploaded next to the original.
    storage_key: Mapped[str] = mapped_column(unique=True)
    thumbnail_key: Mapped[str] = mapped_column(unique=True)
    file_name: Mapped[str | None]
    file_format: Mapped[str | None]
    width_px: Mapped[int | None]
    height_px: Mapped[int | None]
    img_size_bytes: Mapped[int | None] = mapped_column(BigInteger)
    alt_text: Mapped[str | None]
    title: Mapped[str | None]
    # Set when the R2 delete is requested/confirmed; purge_error records a failed attempt.
    deleted_at: Mapped[datetime | None]
    purge_error: Mapped[str | None]
