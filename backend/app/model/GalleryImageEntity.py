from datetime import datetime

from sqlalchemy import BigInteger, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity


class GalleryImageEntity(BaseEntity):
    __tablename__ = "gallery_images"

    gallery_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("galleries.gallery_id", ondelete="CASCADE"), primary_key=True
    )
    # No cascade: deleting the Cloudinary file is a separate, retryable step.
    media_asset_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("media_assets.media_asset_id"), primary_key=True, index=True
    )
    sort_order: Mapped[int] = mapped_column(server_default="0")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    gallery: Mapped["GalleryEntity"] = relationship(back_populates="images")
    media_asset: Mapped["MediaAssetEntity"] = relationship()
