from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model.PackageEntity import PackageEntity


class PackageRepo:

    def __init__(self, db: Session):
        self.db = db

    # List active packages in display order (pricing page, contact form picker)
    def list_active(self) -> Sequence[PackageEntity]:
        stmt = (select(PackageEntity)
                .where(PackageEntity.is_active.is_(True))
                .order_by(PackageEntity.sort_order, PackageEntity.package_id))
        return self.db.scalars(stmt).all()
