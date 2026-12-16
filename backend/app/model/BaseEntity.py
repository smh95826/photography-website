from datetime import datetime
from typing import Any

from sqlalchemy import MetaData, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# Deterministic constraint/index names so they are predictable in DDL and error messages.
NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class BaseEntity(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)

    # All datetimes are timezone-aware (timestamptz); store UTC.
    type_annotation_map = {
        datetime: TIMESTAMP(timezone=True),
        dict[str, Any]: JSONB,
    }


class TimestampAddIn:
    created_timestamp: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_timestamp: Mapped[datetime] = mapped_column(
        server_default=func.now(), onupdate=func.now()
    )
