import uuid
from datetime import datetime

from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Identity, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .BaseEntity import BaseEntity, TimestampAddIn


class GalleryEntity(TimestampAddIn, BaseEntity):
    __tablename__ = "galleries"
    __table_args__ = (
        CheckConstraint(
            "gallery_type IN ('client','portfolio')", name="gallery_type_valid"
        ),
        CheckConstraint(
            "status IN ('active','expired','purging','purged')", name="status_valid"
        ),
        CheckConstraint(
            "gallery_type <> 'client' "
            "OR (expires_at IS NOT NULL AND access_code_hash IS NOT NULL)",
            name="client_requires_expiry_and_code",
        ),
    )

    gallery_id: Mapped[int] = mapped_column(
        BigInteger, Identity(always=True), primary_key=True
    )
    # Use in URLs/APIs instead of the sequential gallery_id. uuidv7() is built into PG 18.
    public_id: Mapped[uuid.UUID] = mapped_column(
        unique=True, server_default=text("uuidv7()")
    )
    slug: Mapped[str | None] = mapped_column(unique=True)
    title: Mapped[str]
    description: Mapped[str | None]
    gallery_type: Mapped[str]
    status: Mapped[str] = mapped_column(server_default="active")
    # Hash of the client-entered access code; never store the code itself.
    access_code_hash: Mapped[str | None] = mapped_column(unique=True)
    client_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("clients.client_id"), index=True
    )
    session_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("sessions.session_id"), index=True
    )
    cover_media_asset_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("media_assets.media_asset_id"), index=True
    )
    expires_at: Mapped[datetime | None] = mapped_column(index=True)
    expired_at: Mapped[datetime | None]
    purged_at: Mapped[datetime | None]

    client: Mapped["ClientEntity | None"] = relationship(back_populates="galleries")
    session: Mapped["PhotoSessionEntity | None"] = relationship(back_populates="galleries")
    cover: Mapped["MediaAssetEntity | None"] = relationship(
        foreign_keys=[cover_media_asset_id]
    )
    images: Mapped[list["GalleryImageEntity"]] = relationship(
        back_populates="gallery",
        cascade="all, delete-orphan",
        order_by="GalleryImageEntity.sort_order",
    )
