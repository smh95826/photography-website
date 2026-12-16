from datetime import datetime
from typing import Any

from sqlalchemy import BigInteger, Identity, text
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity, TimestampAddIn


class PageEntity(TimestampAddIn, BaseEntity):
    """CMS page. The frontend renders published_content; edits go to draft_content."""

    __tablename__ = "pages"

    page_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    slug: Mapped[str] = mapped_column(unique=True)  # 'home', 'pricing', ...
    title: Mapped[str]
    draft_content: Mapped[dict[str, Any]] = mapped_column(
        server_default=text("'{}'::jsonb")
    )
    published_content: Mapped[dict[str, Any] | None]
    published_at: Mapped[datetime | None]
