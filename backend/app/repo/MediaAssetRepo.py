from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.MediaAssetEntity import MediaAssetEntity


class MediaAssetRepo:

    def __init__(self, db: Session):
        self.db = db

    # Get a single non-deleted asset
    def get_by_id(self, media_asset_id: int) -> MediaAssetEntity | None:
        stmt = (select(MediaAssetEntity)
                .where(MediaAssetEntity.media_asset_id == media_asset_id,
                       MediaAssetEntity.deleted_at.is_(None)))
        return self.db.scalars(stmt).first()

    # Resolve many asset ids at once (e.g. images referenced inside a page's JSON content)
    def get_by_ids(self, media_asset_ids: list[int]) -> Sequence[MediaAssetEntity]:
        if not media_asset_ids:
            return []
        stmt = (select(MediaAssetEntity)
                .where(MediaAssetEntity.media_asset_id.in_(media_asset_ids),
                       MediaAssetEntity.deleted_at.is_(None)))
        return self.db.scalars(stmt).all()
