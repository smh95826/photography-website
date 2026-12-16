from sqlalchemy import BigInteger, Identity
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity, TimestampAddIn


class BlogCategoryEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "blog_categories"

    blog_category_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    slug: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]