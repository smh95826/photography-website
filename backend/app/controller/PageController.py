from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.repo.MediaAssetRepo import MediaAssetRepo
from app.repo.PageRepo import PageRepo
from app.schema.PageSchema import PagePublicResponse
from app.service.MediaService import collect_media_ids, to_media_public

router = APIRouter(prefix="/api/pages", tags=["pages"])


# Published CMS page (home, pricing, ...) plus the images its content references
@router.get("/{slug}", response_model=PagePublicResponse)
def get_page(slug: str, db: Session = Depends(PostgresConfig.get_db)):
    page = PageRepo(db).get_published_by_slug(slug)
    if page is None:
        raise HTTPException(status_code=404, detail="Page not found")

    media_ids = collect_media_ids(page.published_content)
    assets = MediaAssetRepo(db).get_by_ids(list(media_ids))
    media = {a.media_asset_id: m for a in assets if (m := to_media_public(a)) is not None}

    return PagePublicResponse(
        slug=page.slug,
        title=page.title,
        published_content=page.published_content,
        published_at=page.published_at,
        media=media,
    )
