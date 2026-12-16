from sqlalchemy import BigInteger, ForeignKey, Identity, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class SiteMediaEntity(TimestampAddIn, BaseEntity):
    """Maps a named site slot (logo, home_hero, footer_feed, ...) to a media asset."""

    __tablename__ = "site_media"
    __table_args__ = (
        UniqueConstraint("slot_key", "media_asset_id", name="slot_asset_unique"),
    )

    site_media_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    slot_key: Mapped[str] = mapped_column(index=True)
    media_asset_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("media_assets.media_asset_id"), index=True
    )
    sort_order: Mapped[int] = mapped_column(server_default="0")

    media_asset: Mapped["MediaAssetEntity"] = relationship()