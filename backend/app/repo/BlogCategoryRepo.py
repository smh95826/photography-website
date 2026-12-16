from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.BlogCategoryEntity import BlogCategoryEntity


class BlogCategoryRepo:

    def __init__(self, db: Session):
        self.db = db

    # List all categories alphabetically
    def list_all(self) -> Sequence[BlogCategoryEntity]:
        stmt = select(BlogCategoryEntity).order_by(BlogCategoryEntity.name)
        return self.db.scalars(stmt).all()

    def get_by_slug(self, slug: str) -> BlogCategoryEntity | None:
        stmt = select(BlogCategoryEntity).where(BlogCategoryEntity.slug == slug)
        return self.db.scalars(stmt).first()
