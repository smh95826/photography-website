from sqlalchemy import BigInteger, Identity, true
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity, TimestampAddIn


class TestimonialEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "testimonials"

    testimonial_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    author_name: Mapped[str]
    quote: Mapped[str]
    is_published: Mapped[bool] = mapped_column(server_default=true())
    sort_order: Mapped[int] = mapped_column(server_default="0")