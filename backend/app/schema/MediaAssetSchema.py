from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class MediaAssetCreate(BaseModel):
    """Registers a photo and its thumbnail already uploaded to R2."""
    storage_key: str = Field(min_length=1, max_length=500)
    thumbnail_key: str = Field(min_length=1, max_length=500)
    file_name: str | None = Field(default=None, max_length=300)
    file_format: str | None = Field(default=None, max_length=20)
    width_px: int | None = Field(default=None, gt=0)
    height_px: int | None = Field(default=None, gt=0)
    img_size_bytes: int | None = Field(default=None, ge=0)
    alt_text: str | None = Field(default=None, max_length=500)
    title: str | None = Field(default=None, max_length=300)


class MediaAssetUpdate(BaseModel):
    """Only descriptive text is editable; storage keys are fixed."""
    alt_text: str | None = Field(default=None, max_length=500)
    title: str | None = Field(default=None, max_length=300)


class MediaAssetResponse(MediaAssetCreate):
    model_config = ConfigDict(from_attributes=True)
    media_asset_id: int
    deleted_at: datetime | None
    created_timestamp: datetime
    updated_timestamp: datetime
