from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.repo.GalleryImageRepo import GalleryImageRepo
from app.repo.GalleryRepo import GalleryRepo
from app.schema.GallerySchema import PortfolioGalleryDetail, PortfolioGalleryListItem
from app.service.MediaService import to_media_public, to_media_public_list

router = APIRouter(prefix="/api/portfolio", tags=["portfolio"])


# Active portfolio galleries with cover images
@router.get("/galleries", response_model=list[PortfolioGalleryListItem])
def list_galleries(db: Session = Depends(PostgresConfig.get_db)):
    galleries = GalleryRepo(db).list_portfolio()
    return [
        PortfolioGalleryListItem(
            slug=g.slug,
            title=g.title,
            description=g.description,
            cover=to_media_public(g.cover),
        )
        for g in galleries
    ]


# One portfolio gallery with its images in display order
@router.get("/galleries/{slug}", response_model=PortfolioGalleryDetail)
def get_gallery(slug: str, db: Session = Depends(PostgresConfig.get_db)):
    gallery = GalleryRepo(db).get_portfolio_by_slug(slug)
    if gallery is None:
        raise HTTPException(status_code=404, detail="Gallery not found")

    images = GalleryImageRepo(db).list_by_gallery_id(gallery.gallery_id)
    return PortfolioGalleryDetail(
        slug=gallery.slug,
        title=gallery.title,
        description=gallery.description,
        cover=to_media_public(gallery.cover),
        images=to_media_public_list(i.media_asset for i in images),
    )
