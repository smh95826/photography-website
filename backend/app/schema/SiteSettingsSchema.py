from pydantic import BaseModel


class SiteSettingsResponse(BaseModel):
    """Public business info for the header and footer."""
    name: str
    url: str | None = None
    general_email: str | None = None
    instagram: str | None = None
    facebook: str | None = None
    pinterest: str | None = None
    slogan: str | None = None
    subslogan: str | None = None