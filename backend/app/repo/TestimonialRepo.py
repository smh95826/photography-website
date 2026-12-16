from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.TestimonialEntity import TestimonialEntity


class TestimonialRepo:

    def __init__(self, db: Session):
        self.db = db

    # List published testimonials in display order
    def list_published(self) -> Sequence[TestimonialEntity]:
        stmt = (select(TestimonialEntity)
                .where(TestimonialEntity.is_published.is_(True))
                .order_by(TestimonialEntity.sort_order, TestimonialEntity.testimonial_id))
        return self.db.scalars(stmt).all()
