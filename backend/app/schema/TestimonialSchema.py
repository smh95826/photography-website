from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TestimonialCreate(BaseModel):
    author_name: str = Field(min_length=1, max_length=200)
    quote: str = Field(min_length=1, max_length=5000)
    is_published: bool = True
    sort_order: int = 0


class TestimonialUpdate(BaseModel):
    author_name: str | None = Field(default=None, min_length=1, max_length=200)
    quote: str | None = Field(default=None, min_length=1, max_length=5000)
    is_published: bool | None = None
    sort_order: int | None = None


class TestimonialResponse(TestimonialCreate):
    model_config = ConfigDict(from_attributes=True)

    testimonial_id: int
    created_timestamp: datetime
    updated_timestamp: datetime


class TestimonialPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    author_name: str
    quote: str
