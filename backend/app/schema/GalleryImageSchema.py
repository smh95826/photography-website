from datetime import datetime

from pydantic import BaseModel, ConfigDict


class GalleryImageCreate(BaseModel):
    media_asset_id: int
    sort_order: int = 0


class GalleryImageUpdate(BaseModel):
    sort_order: int


class GalleryImageResponse(GalleryImageCreate):
    model_config = ConfigDict(from_attributes=True)

    gallery_id: int
    created_at: datetime
