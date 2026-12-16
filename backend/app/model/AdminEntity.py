from sqlalchemy import BigInteger, Identity, true
from sqlalchemy.orm import Mapped, mapped_column
from .BaseEntity import BaseEntity, TimestampAddIn

class AdminEntity(TimestampAddIn, BaseEntity):

    __tablename__ = "admins"

    admin_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    first_name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
