from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from .Common import SLUG_PATTERN
from .MediaAssetSchema import MediaPublic


class PageCreate(BaseModel):
    slug: str = Field(min_length=1, max_length=200, pattern=SLUG_PATTERN)
    title: str = Field(min_length=1, max_length=200)
    draft_content: dict[str, Any] = Field(default_factory=dict)


class PageUpdate(BaseModel):
    """Edits always go to the draft. Publishing copies draft_content to published_content."""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    draft_content: dict[str, Any] | None = None


class PageResponse(PageCreate):
    """Admin view, includes the draft."""

    model_config = ConfigDict(from_attributes=True)

    page_id: int
    published_content: dict[str, Any] | None
    published_at: datetime | None
    created_timestamp: datetime
    updated_timestamp: datetime


class PagePublicResponse(BaseModel):
    """What the Next.js frontend receives. Never exposes draft_content."""

    model_config = ConfigDict(from_attributes=True)

    slug: str
    title: str
    published_content: dict[str, Any]
    published_at: datetime | None
    # Images referenced in published_content by "media_asset_id", keyed by that id.
    media: dict[int, MediaPublic] = Field(default_factory=dict)
