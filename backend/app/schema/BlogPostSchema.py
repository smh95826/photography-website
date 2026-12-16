from datetime import datetime
from typing import Any, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

from .BlogCategorySchema import BlogCategoryPublicResponse
from .Common import SLUG_PATTERN
from .MediaAssetSchema import MediaPublic

BlogPostStatus = Literal["draft", "published"]


class BlogPostCreate(BaseModel):
    slug: str = Field(min_length=1, max_length=200, pattern=SLUG_PATTERN)
    title: str = Field(min_length=1, max_length=200)
    excerpt: str | None = Field(default=None, max_length=1000)
    cover_media_asset_id: int | None = None
    content: dict[str, Any] = Field(default_factory=dict)
    status: BlogPostStatus = "draft"
    published_at: AwareDatetime | None = None
    author_admin_id: int | None = None
    category_ids: list[int] = Field(default_factory=list)


class BlogPostUpdate(BaseModel):
    slug: str | None = Field(default=None, min_length=1, max_length=200, pattern=SLUG_PATTERN)
    title: str | None = Field(default=None, min_length=1, max_length=200)
    excerpt: str | None = Field(default=None, max_length=1000)
    cover_media_asset_id: int | None = None
    content: dict[str, Any] | None = None
    status: BlogPostStatus | None = None
    published_at: AwareDatetime | None = None
    author_admin_id: int | None = None
    category_ids: list[int] | None = None


class BlogPostResponse(BlogPostCreate):
    model_config = ConfigDict(from_attributes=True)

    blog_post_id: int
    created_timestamp: datetime
    updated_timestamp: datetime


class BlogPostSummary(BaseModel):
    """One card in the blog list."""
    slug: str
    title: str
    excerpt: str | None
    cover: MediaPublic | None
    published_at: datetime
    categories: list[BlogCategoryPublicResponse]


class BlogPostPublicResponse(BlogPostSummary):
    """Full post for the blog page. author_name is the admin's first name only."""
    content: dict[str, Any]
    author_name: str | None


class BlogPostListResponse(BaseModel):
    items: list[BlogPostSummary]
    total: int
    limit: int
    offset: int
