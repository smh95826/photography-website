from datetime import datetime
from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

SessionStatus = Literal["requested", "confirmed", "completed", "cancelled"]


class PhotoSessionCreate(BaseModel):
    client_id: int
    package_id: int
    # Must include a timezone offset so the stored instant is unambiguous.
    session_datetime: AwareDatetime
    location: str | None = Field(default=None, max_length=300)
    status: SessionStatus = "requested"
    notes: str | None = None


class PhotoSessionUpdate(BaseModel):
    package_id: int | None = None
    session_datetime: AwareDatetime | None = None
    location: str | None = Field(default=None, max_length=300)
    status: SessionStatus | None = None
    notes: str | None = None


class PhotoSessionResponse(PhotoSessionCreate):
    model_config = ConfigDict(from_attributes=True)

    session_id: int
    created_timestamp: datetime
    updated_timestamp: datetime
