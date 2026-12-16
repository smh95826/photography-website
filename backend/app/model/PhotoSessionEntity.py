from datetime import datetime

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Identity
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class PhotoSessionEntity(TimestampAddIn, BaseEntity):
    """A session booked by a client. Named PhotoSession to avoid clashing with SQLAlchemy's Session."""

    __tablename__ = "sessions"
    __table_args__ = (
        CheckConstraint(
            "status IN ('requested','confirmed','completed','cancelled')",
            name="status_valid",
        ),
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    client_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("clients.client_id"), index=True
    )
    package_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("packages.package_id"), index=True
    )
    session_datetime: Mapped[datetime] = mapped_column(index=True)
    location: Mapped[str | None]
    status: Mapped[str] = mapped_column(server_default="requested")
    notes: Mapped[str | None]

    client: Mapped["ClientEntity"] = relationship(back_populates="sessions")
    package: Mapped["PackageEntity"] = relationship(back_populates="sessions")
    galleries: Mapped[list["GalleryEntity"]] = relationship(back_populates="session")
    invoices: Mapped[list["InvoiceEntity"]] = relationship(back_populates="session")
