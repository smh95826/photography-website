from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.repo.TestimonialRepo import TestimonialRepo
from app.schema.TestimonialSchema import TestimonialPublicResponse

router = APIRouter(prefix="/api/testimonials", tags=["testimonials"])


# Published testimonials in display order
@router.get("", response_model=list[TestimonialPublicResponse])
def list_testimonials(db: Session = Depends(PostgresConfig.get_db)):
    return TestimonialRepo(db).list_published()
