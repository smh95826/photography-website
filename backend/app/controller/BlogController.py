from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.model.BlogPostEntity import BlogPostEntity
from app.repo.BlogCategoryRepo import BlogCategoryRepo
from app.repo.BlogPostRepo import BlogPostRepo
from app.schema.BlogCategorySchema import BlogCategoryPublicResponse
from app.schema.BlogPostSchema import BlogPostListResponse, BlogPostPublicResponse, BlogPostSummary
from app.service.MediaService import to_media_public

router = APIRouter(prefix="/api/blog", tags=["blog"])


def _to_summary(post: BlogPostEntity) -> BlogPostSummary:
    return BlogPostSummary(
        slug=post.slug,
        title=post.title,
        excerpt=post.excerpt,
        cover=to_media_public(post.cover),
        published_at=post.published_at,
        categories=[BlogCategoryPublicResponse.model_validate(c) for c in post.categories],
    )


# Page of published posts, newest first. Optional category filter.
@router.get("/posts", response_model=BlogPostListResponse)
def list_posts(category: str | None = None,
               limit: int = Query(10, ge=1, le=50),
               offset: int = Query(0, ge=0),
               db: Session = Depends(PostgresConfig.get_db)):
    repo = BlogPostRepo(db)
    posts = repo.list_published(limit=limit, offset=offset, category_slug=category)
    return BlogPostListResponse(
        items=[_to_summary(p) for p in posts],
        total=repo.count_published(category),
        limit=limit,
        offset=offset,
    )


# One published post. Only the author's first name is exposed.
@router.get("/posts/{slug}", response_model=BlogPostPublicResponse)
def get_post(slug: str, db: Session = Depends(PostgresConfig.get_db)):
    post = BlogPostRepo(db).get_published_by_slug(slug)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return BlogPostPublicResponse(
        **_to_summary(post).model_dump(),
        content=post.content,
        author_name=post.author.first_name if post.author else None,
    )


@router.get("/categories", response_model=list[BlogCategoryPublicResponse])
def list_categories(db: Session = Depends(PostgresConfig.get_db)):
    return BlogCategoryRepo(db).list_all()
