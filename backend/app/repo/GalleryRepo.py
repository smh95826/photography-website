from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.model.GalleryEntity import GalleryEntity


class GalleryRepo:

    def __init__(self, db: Session):
        self.db = db

    # List active portfolio galleries with their cover asset, newest first
    def list_portfolio(self) -> Sequence[GalleryEntity]:
        stmt = (select(GalleryEntity)
                .options(joinedload(GalleryEntity.cover))
                .where(GalleryEntity.gallery_type == "portfolio",
                       GalleryEntity.status == "active",
                       GalleryEntity.slug.is_not(None))
                .order_by(GalleryEntity.created_timestamp.desc()))
        return self.db.scalars(stmt).all()

    # Get one active portfolio gallery by slug
    def get_portfolio_by_slug(self, slug: str) -> GalleryEntity | None:
        stmt = (select(GalleryEntity)
                .options(joinedload(GalleryEntity.cover))
                .where(GalleryEntity.slug == slug,
                       GalleryEntity.gallery_type == "portfolio",
                       GalleryEntity.status == "active"))
        return self.db.scalars(stmt).first()
