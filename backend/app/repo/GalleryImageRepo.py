from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.model.GalleryImageEntity import GalleryImageEntity
from app.model.MediaAssetEntity import MediaAssetEntity


class GalleryImageRepo:

    def __init__(self, db: Session):
        self.db = db

    # List a gallery's images in display order, skipping assets already deleted
    def list_by_gallery_id(self, gallery_id: int) -> Sequence[GalleryImageEntity]:
        stmt = (select(GalleryImageEntity)
                .join(GalleryImageEntity.media_asset)
                .options(joinedload(GalleryImageEntity.media_asset))
                .where(GalleryImageEntity.gallery_id == gallery_id,
                       MediaAssetEntity.deleted_at.is_(None))
                .order_by(GalleryImageEntity.sort_order, GalleryImageEntity.media_asset_id))
        return self.db.scalars(stmt).all()
