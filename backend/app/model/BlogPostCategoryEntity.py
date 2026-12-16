from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity


class BlogPostCategoryEntity(BaseEntity):
    """Join table between blog posts and categories."""

    __tablename__ = "blog_post_categories"

    blog_post_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("blog_posts.blog_post_id", ondelete="CASCADE"), primary_key=True
    )
    blog_category_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("blog_categories.blog_category_id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )