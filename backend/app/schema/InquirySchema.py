from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

InquiryStatus = Literal["new", "contacted", "converted", "closed"]


class InquiryCreate(BaseModel):
    """Public contact/booking form. Length limits matter because this endpoint is open to anyone."""

    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    inquiry_type: str | None = Field(default=None, max_length=50)
    message: str | None = Field(default=None, max_length=5000)
    # Booking-form fields.
    package_id: int | None = None
    preferred_date: date | None = None


class InquirySubmission(InquiryCreate):
    """Public form payload. `website` is a honeypot: the frontend renders it hidden, real visitors
    leave it empty, and bots tend to fill it in. It is never stored."""
    website: str | None = None


class InquiryUpdate(BaseModel):
    """Admin-only: triage an inquiry."""

    status: InquiryStatus | None = None
    client_id: int | None = None


class InquiryResponse(InquiryCreate):
    """Admin view of an inquiry."""

    model_config = ConfigDict(from_attributes=True)

    inquiry_id: int
    status: InquiryStatus
    client_id: int | None
    autoresponse_sent_at: datetime | None
    created_timestamp: datetime
    updated_timestamp: datetime
