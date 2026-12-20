from dataclasses import asdict

from fastapi import APIRouter

from app.config.BusinessInfo import BUSINESS_INFO
from app.schema.SiteSettingsSchema import SiteSettingsResponse

router = APIRouter(prefix="/api", tags=["site"])


# Business info for the header and footer (from config, no database call)
@router.get("/site-settings", response_model=SiteSettingsResponse)
def get_site_settings():
    return SiteSettingsResponse(**asdict(BUSINESS_INFO))


