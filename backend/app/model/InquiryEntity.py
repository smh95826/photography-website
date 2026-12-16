from datetime import date, datetime

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Identity
from sqlalchemy.orm import Mapped, mapped_column

from .BaseEntity import BaseEntity, TimestampAddIn


class InquiryEntity(TimestampAddIn, BaseEntity):
    """Contact / booking form submissions from the frontend."""

    __tablename__ = "inquiries"
    __table_args__ = (
        CheckConstraint(
            "status IN ('new','contacted','converted','closed')", name="status_valid"
        ),
    )

    inquiry_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    email: Mapped[str]
    phone: Mapped[str | None]
    first_name: Mapped[str | None]
    last_name: Mapped[str | None]
    inquiry_type: Mapped[str | None]
    message: Mapped[str | None]
    status: Mapped[str] = mapped_column(server_default="new")
    # Set once the inquiry becomes a client.
    client_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("clients.client_id"), index=True
    )
    # Booking-form fields.
    package_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("packages.package_id"), index=True
    )
    preferred_date: Mapped[date | None]
    autoresponse_sent_at: Mapped[datetime | None]
