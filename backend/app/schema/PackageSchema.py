from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from .Common import ImagePath


class PackageCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = None
    session_type: str = Field(min_length=1, max_length=100)
    duration_minutes: int = Field(gt=0)
    min_deliverable_images: int = Field(ge=0)
    price: Decimal | None = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    price_max: Decimal | None = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    features: list[str] = Field(default_factory=list)
    image: ImagePath | None = None
    sort_order: int = 0
    is_active: bool = True


class PackageUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    session_type: str | None = Field(default=None, min_length=1, max_length=100)
    duration_minutes: int | None = Field(default=None, gt=0)
    min_deliverable_images: int | None = Field(default=None, ge=0)
    price: Decimal | None = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    price_max: Decimal | None = Field(default=None, ge=0, max_digits=10, decimal_places=2)
    features: list[str] | None = None
    image: ImagePath | None = None
    sort_order: int | None = None
    is_active: bool | None = None


class PackageResponse(PackageCreate):
    model_config = ConfigDict(from_attributes=True)

    package_id: int
    created_timestamp: datetime
    updated_timestamp: datetime


class PackagePublicResponse(BaseModel):
    """Pricing page view of a package."""
    model_config = ConfigDict(from_attributes=True)

    package_id: int
    name: str
    description: str | None
    session_type: str
    duration_minutes: int
    min_deliverable_images: int
    price: Decimal | None
    price_max: Decimal | None
    features: list[str]
    image: str | None
