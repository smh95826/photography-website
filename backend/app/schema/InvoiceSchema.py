from datetime import date, datetime
from decimal import Decimal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class InvoiceCreate(BaseModel):
    client_id: int
    session_id: int | None = None
    # Object path in the private GCS bucket.
    invoice_file_path: str = Field(min_length=1, max_length=500)
    invoice_amount: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    due_date: date


class InvoiceUpdate(BaseModel):
    session_id: int | None = None
    invoice_file_path: str | None = Field(default=None, min_length=1, max_length=500)
    invoice_amount: Decimal | None = Field(
        default=None, ge=0, max_digits=10, decimal_places=2
    )
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    due_date: date | None = None
    paid_at: AwareDatetime | None = None


class InvoiceResponse(InvoiceCreate):
    model_config = ConfigDict(from_attributes=True)

    invoice_id: int
    paid_at: datetime | None
    fully_paid: bool
    created_timestamp: datetime
    updated_timestamp: datetime
