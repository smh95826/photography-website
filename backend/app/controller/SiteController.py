from dataclasses import asdict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.config.BusinessInfo import BUSINESS_INFO
from app.repo.SiteMediaRepo import SiteMediaRepo
from app.schema.MediaAssetSchema import MediaPublic
from app.schema.SiteSettingsSchema import SiteSettingsResponse
from app.service.MediaService import to_media_public_list

router = APIRouter(prefix="/api", tags=["site"])


# Business info for the header and footer (from config, no database call)
@router.get("/site-settings", response_model=SiteSettingsResponse)
def get_site_settings():
    return SiteSettingsResponse(**asdict(BUSINESS_INFO))


# Images assigned to a named site slot (logo, home_hero, footer_feed, ...) in display order
@router.get("/site-media/{slot_key}", response_model=list[MediaPublic])
def get_site_media(slot_key: str, db: Session = Depends(PostgresConfig.get_db)):
    rows = SiteMediaRepo(db).list_by_slot(slot_key)
    return to_media_public_list(row.media_asset for row in rows)
