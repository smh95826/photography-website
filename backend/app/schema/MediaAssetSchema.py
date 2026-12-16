from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

DeliveryType = Literal["upload", "authenticated"]
OwnerType = Literal["gallery", "site", "portfolio", "blog"]


class MediaAssetCreate(BaseModel):
    """Registers a file already uploaded to Cloudinary."""

    cloudinary_asset_id: str = Field(min_length=1, max_length=200)
    cloudinary_public_id: str = Field(min_length=1, max_length=500)
    resource_type: str = Field(default="image", max_length=20)
    delivery_type: DeliveryType = "upload"
    owner_type: OwnerType
    file_name: str | None = Field(default=None, max_length=300)
    file_format: str | None = Field(default=None, max_length=20)
    width_px: int | None = Field(default=None, gt=0)
    height_px: int | None = Field(default=None, gt=0)
    img_size_bytes: int | None = Field(default=None, ge=0)
    alt_text: str | None = Field(default=None, max_length=500)
    title: str | None = Field(default=None, max_length=300)


class MediaAssetUpdate(BaseModel):
    """Only descriptive text is editable; Cloudinary identifiers and ownership are fixed."""

    alt_text: str | None = Field(default=None, max_length=500)
    title: str | None = Field(default=None, max_length=300)


class MediaAssetResponse(MediaAssetCreate):
    model_config = ConfigDict(from_attributes=True)

    media_asset_id: int
    deleted_at: datetime | None
    created_timestamp: datetime
    updated_timestamp: datetime


class MediaPublic(BaseModel):
    """What the frontend needs to render an image. The URL is built at request time, never stored."""
    media_asset_id: int
    url: str
    width_px: int | None = None
    height_px: int | None = None
    alt_text: str | None = None
