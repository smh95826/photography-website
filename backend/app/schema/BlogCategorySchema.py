from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from .Common import SLUG_PATTERN


class BlogCategoryCreate(BaseModel):
    slug: str = Field(min_length=1, max_length=100, pattern=SLUG_PATTERN)
    name: str = Field(min_length=1, max_length=100)


class BlogCategoryUpdate(BaseModel):
    slug: str | None = Field(default=None, min_length=1, max_length=100, pattern=SLUG_PATTERN)
    name: str | None = Field(default=None, min_length=1, max_length=100)


class BlogCategoryResponse(BlogCategoryCreate):
    model_config = ConfigDict(from_attributes=True)

    blog_category_id: int
    created_timestamp: datetime
    updated_timestamp: datetime


class BlogCategoryPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    slug: str
    name: str
