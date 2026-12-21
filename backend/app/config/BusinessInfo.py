from dataclasses import dataclass

@dataclass(frozen=True)
class BusinessInfo:
    name: str = "Harris Photo Co"
    url: str | None = "https://harrisphotoco.com"
    general_email: str | None = "hello@harrisphotoco.com"
    # phone: str | None = "555-0199"
    instagram: str | None = "@harrisphotoco"
    facebook: str | None = None
    pinterest: str | None = None
    slogan: str | None = "Your catchy slogan"
    subslogan: str | None = None

BUSINESS_INFO = BusinessInfo()
