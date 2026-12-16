from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AdminCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    email: EmailStr


class AdminUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None


class AdminResponse(AdminCreate):
    model_config = ConfigDict(from_attributes=True)

    admin_id: int
    created_timestamp: datetime
    updated_timestamp: datetime
