from sqlalchemy.orm import Session

from app.model.InquiryEntity import InquiryEntity
from app.schema.InquirySchema import InquiryCreate


class InquiryRepo:

    def __init__(self, db: Session):
        self.db = db

    # Save a contact/booking form submission. The caller commits.
    def create(self, inquiry: InquiryCreate) -> InquiryEntity:
        entity = InquiryEntity(**inquiry.model_dump())
        self.db.add(entity)
        return entity
