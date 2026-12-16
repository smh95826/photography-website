from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.PageEntity import PageEntity


class PageRepo:

    def __init__(self, db: Session):
        self.db = db

    # Get a page's published content by slug ('home', 'pricing', ...). Unpublished pages are not returned.
    def get_published_by_slug(self, slug: str) -> PageEntity | None:
        stmt = (select(PageEntity)
                .where(PageEntity.slug == slug,
                       PageEntity.published_content.is_not(None)))
        return self.db.scalars(stmt).first()
