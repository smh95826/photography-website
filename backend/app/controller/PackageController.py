from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config import PostgresConfig
from app.repo.PackageRepo import PackageRepo
from app.schema.PackageSchema import PackagePublicResponse

router = APIRouter(prefix="/api/packages", tags=["packages"])


# Active packages in display order (pricing page, contact form picker)
@router.get("", response_model=list[PackagePublicResponse])
def list_packages(db: Session = Depends(PostgresConfig.get_db)):
    return PackageRepo(db).list_active()
