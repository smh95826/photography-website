from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SiteMediaCreate(BaseModel):
    slot_key: str = Field(min_length=1, max_length=100)
    media_asset_id: int
    sort_order: int = 0


class SiteMediaUpdate(BaseModel):
    sort_order: int | None = None


class SiteMediaResponse(SiteMediaCreate):
    model_config = ConfigDict(from_attributes=True)

    site_media_id: int
    created_timestamp: datetime
    updated_timestamp: datetime