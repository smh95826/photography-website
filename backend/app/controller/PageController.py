from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.repo.PageRepo import PageRepo
from app.schema.PageSchema import PagePublicResponse

router = APIRouter(prefix="/api/pages", tags=["pages"])


# Published CMS page (home, pricing, ...). Images in its content are filenames the frontend resolves.
@router.get("/{slug}", response_model=PagePublicResponse)
def get_page(slug: str, db: Session = Depends(PostgresConfig.get_db)):
    page = PageRepo(db).get_published_by_slug(slug)
    if page is None:
        raise HTTPException(status_code=404, detail="Page not found")


    return PagePublicResponse(
        slug=page.slug,
        title=page.title,
        published_content=page.published_content,
        published_at=page.published_at,
    )
