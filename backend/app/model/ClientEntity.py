from sqlalchemy import BigInteger, Identity, Index, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class ClientEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "clients"
    __table_args__ = (
        Index("uq_clients_email_lower", text("lower(email)"), unique=True),
    )

    client_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    first_name: Mapped[str]
    last_name: Mapped[str]
    email: Mapped[str | None]
    phone: Mapped[str | None]

    sessions: Mapped[list["PhotoSessionEntity"]] = relationship(back_populates="client")
    invoices: Mapped[list["InvoiceEntity"]] = relationship(back_populates="client")
    galleries: Mapped[list["GalleryEntity"]] = relationship(back_populates="client")
