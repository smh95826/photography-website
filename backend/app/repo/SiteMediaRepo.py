from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.model.MediaAssetEntity import MediaAssetEntity
from app.model.SiteMediaEntity import SiteMediaEntity


class SiteMediaRepo:

    def __init__(self, db: Session):
        self.db = db

    # Get the assets assigned to a site slot (logo, home_hero, footer_feed, ...) in display order
    def list_by_slot(self, slot_key: str) -> Sequence[SiteMediaEntity]:
        stmt = (select(SiteMediaEntity)
                .join(SiteMediaEntity.media_asset)
                .options(joinedload(SiteMediaEntity.media_asset))
                .where(SiteMediaEntity.slot_key == slot_key,
                       MediaAssetEntity.deleted_at.is_(None))
                .order_by(SiteMediaEntity.sort_order, SiteMediaEntity.site_media_id))
        return self.db.scalars(stmt).all()
