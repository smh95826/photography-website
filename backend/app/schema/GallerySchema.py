import uuid
from datetime import datetime
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

from .Common import SLUG_PATTERN
from .MediaAssetSchema import MediaPublic

GalleryType = Literal["client", "portfolio"]
GalleryStatus = Literal["active", "expired", "purging", "purged"]


class GalleryCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    gallery_type: GalleryType
    slug: str | None = Field(default=None, max_length=200, pattern=SLUG_PATTERN)
    client_id: int | None = None
    session_id: int | None = None
    cover_media_asset_id: int | None = None
    expires_at: AwareDatetime | None = None

    @model_validator(mode="after")
    def client_gallery_requires_expiry(self):
        # Mirrors the database CHECK constraint (the access code is generated server-side).
        if self.gallery_type == "client" and self.expires_at is None:
            raise ValueError("client galleries require expires_at")
        return self


class GalleryUpdate(BaseModel):
    """Status, type and access code are not editable here; the expiry job and code reset own those."""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    slug: str | None = Field(default=None, max_length=200, pattern=SLUG_PATTERN)
    cover_media_asset_id: int | None = None
    expires_at: AwareDatetime | None = None


class GalleryResponse(GalleryCreate):
    """Admin view. access_code_hash is deliberately not included."""

    model_config = ConfigDict(from_attributes=True)

    gallery_id: int
    public_id: uuid.UUID
    status: GalleryStatus
    expired_at: datetime | None
    purged_at: datetime | None
    created_timestamp: datetime
    updated_timestamp: datetime


class GalleryCreatedResponse(GalleryResponse):
    """Returned once when a client gallery is created. Only the hash is stored, so the plain code can't be shown again."""

    access_code: str | None = None


# --- Client-facing (public) ---


class GalleryAccessRequest(BaseModel):
    code: str = Field(min_length=1, max_length=64)


class GalleryPublicImage(BaseModel):
    media_asset_id: int
    # Built at request time (signed URL for authenticated assets), never stored.
    url: str
    width_px: int | None = None
    height_px: int | None = None
    alt_text: str | None = None


class GalleryPublicResponse(BaseModel):
    title: str
    description: str | None = None
    expires_at: datetime | None = None
    images: list[GalleryPublicImage]


class PortfolioGalleryListItem(BaseModel):
    """One tile on the gallery home section."""
    slug: str
    title: str
    description: str | None = None
    cover: MediaPublic | None = None


class PortfolioGalleryDetail(PortfolioGalleryListItem):
    """Portfolio gallery modal with its images in display order."""
    images: list[MediaPublic]
