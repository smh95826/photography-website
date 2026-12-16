from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Identity, Numeric
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class InvoiceEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "invoices"
    __table_args__ = (
        CheckConstraint("invoice_amount >= 0", name="amount_non_negative"),
    )

    invoice_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    client_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("clients.client_id"), index=True
    )
    session_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("sessions.session_id"), index=True
    )
    # Object path in a private GCS bucket (served via signed URLs), not a Cloudinary asset.
    invoice_file_path: Mapped[str]
    invoice_amount: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    currency: Mapped[str] = mapped_column(server_default="USD")
    due_date: Mapped[date]
    paid_at: Mapped[datetime | None]

    client: Mapped["ClientEntity"] = relationship(back_populates="invoices")
    session: Mapped["PhotoSessionEntity | None"] = relationship(back_populates="invoices")

    @hybrid_property
    def fully_paid(self) -> bool:
        return self.paid_at is not None

    @fully_paid.inplace.expression
    @classmethod
    def _fully_paid_expression(cls):
        return cls.paid_at.is_not(None)
