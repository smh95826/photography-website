import uuid
from datetime import datetime
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

GalleryStatus = Literal["active", "expired", "purging", "purged"]


class GalleryCreate(BaseModel):
    """Client galleries only. Portfolio galleries are folders in the frontend repo."""
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    client_id: int | None = None
    session_id: int | None = None
    cover_media_asset_id: int | None = None
    expires_at: AwareDatetime


class GalleryUpdate(BaseModel):
    """Status and access code are not editable here; the expiry job and code reset own those."""
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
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
    """Returned once when a gallery is created. Only the hash is stored, so the plain code can't be shown again."""
    access_code: str | None = None


# --- Client-facing (public) ---

class GalleryAccessRequest(BaseModel):
    code: str = Field(min_length=1, max_length=64)


class GalleryPublicImage(BaseModel):
    media_asset_id: int
    # All URLs are short-lived presigned R2 URLs built at request time, never stored.
    url: str  # full resolution, for the full-screen viewer
    thumbnail_url: str  # for the gallery grid
    download_url: str  # original with a Content-Disposition: attachment header
    width_px: int | None = None
    height_px: int | None = None
    alt_text: str | None = None


class GalleryPublicResponse(BaseModel):
    title: str
    description: str | None = None
    expires_at: datetime | None = None
    images: list[GalleryPublicImage]
