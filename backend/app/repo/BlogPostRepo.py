from datetime import datetime, timezone
from typing import Sequence

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.model.BlogCategoryEntity import BlogCategoryEntity
from app.model.BlogPostEntity import BlogPostEntity


class BlogPostRepo:

    def __init__(self, db: Session):
        self.db = db

    # Base statement: published and already past its publish date, optionally within one category
    def _published_stmt(self, category_slug: str | None = None) -> Select[tuple[BlogPostEntity]]:
        stmt = (select(BlogPostEntity)
                .where(BlogPostEntity.status == "published",
                       BlogPostEntity.published_at.is_not(None),
                       BlogPostEntity.published_at <= datetime.now(timezone.utc)))
        if category_slug:
            stmt = (stmt.join(BlogPostEntity.categories)
                    .where(BlogCategoryEntity.slug == category_slug))
        return stmt

    # Get one published post with cover, author and categories
    def get_published_by_slug(self, slug: str) -> BlogPostEntity | None:
        stmt = (self._published_stmt()
                .options(joinedload(BlogPostEntity.cover),
                         joinedload(BlogPostEntity.author),
                         selectinload(BlogPostEntity.categories))
                .where(BlogPostEntity.slug == slug))
        return self.db.scalars(stmt).first()

    # Page of published posts, newest first
    def list_published(self, *, limit: int = 10, offset: int = 0,
                       category_slug: str | None = None) -> Sequence[BlogPostEntity]:
        stmt = (self._published_stmt(category_slug)
                .options(joinedload(BlogPostEntity.cover),
                         selectinload(BlogPostEntity.categories))
                .order_by(BlogPostEntity.published_at.desc(), BlogPostEntity.blog_post_id.desc())
                .limit(limit)
                .offset(offset))
        return self.db.scalars(stmt).all()

    # Total published posts, for pagination
    def count_published(self, category_slug: str | None = None) -> int:
        stmt = select(func.count()).select_from(self._published_stmt(category_slug).subquery())
        return self.db.scalar(stmt) or 0
