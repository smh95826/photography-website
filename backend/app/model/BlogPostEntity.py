from datetime import datetime
from typing import Any

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Identity, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class BlogPostEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "blog_posts"
    __table_args__ = (
        CheckConstraint("status IN ('draft','published')", name="status_valid"),
    )

    blog_post_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    slug: Mapped[str] = mapped_column(unique=True)
    title: Mapped[str]
    excerpt: Mapped[str | None]
    cover_media_asset_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("media_assets.media_asset_id"), index=True
    )
    content: Mapped[dict[str, Any]] = mapped_column(server_default=text("'{}'::jsonb"))
    status: Mapped[str] = mapped_column(server_default="draft")
    published_at: Mapped[datetime | None] = mapped_column(index=True)

    author_admin_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("admins.admin_id"), index=True
    )

    cover: Mapped["MediaAssetEntity | None"] = relationship(
        foreign_keys=[cover_media_asset_id]
    )
    author: Mapped["AdminEntity | None"] = relationship()
    categories: Mapped[list["BlogCategoryEntity"]] = relationship(
        secondary="blog_post_categories", order_by="BlogCategoryEntity.name"
    )
