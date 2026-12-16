from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.config.RateLimit import INQUIRY_LIMIT, limiter
from app.repo.InquiryRepo import InquiryRepo
from app.schema.InquirySchema import InquiryCreate, InquirySubmission

router = APIRouter(prefix="/api/inquiries", tags=["inquiries"])


# Contact / booking form submission. slowapi requires the `request` parameter.
@router.post("", status_code=201)
@limiter.limit(INQUIRY_LIMIT)
def create_inquiry(request: Request, payload: InquirySubmission,
                   db: Session = Depends(PostgresConfig.get_db)):
    # Honeypot filled in: pretend it worked so the bot gets no signal, but save nothing.
    if payload.website:
        return {"message": "Inquiry received"}

    try:
        InquiryRepo(db).create(InquiryCreate(**payload.model_dump(exclude={"website"})))
        db.commit()
    except IntegrityError:
        # e.g. package_id does not exist
        db.rollback()
        raise HTTPException(status_code=400, detail="Invalid package")
    except Exception:
        db.rollback()
        raise
    return {"message": "Inquiry received"}
