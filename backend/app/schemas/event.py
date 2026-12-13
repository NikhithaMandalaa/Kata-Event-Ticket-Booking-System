
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    event_code: str = Field(min_length=2, max_length=50)
    name: str = Field(min_length=2, max_length=150)
    venue: str = Field(min_length=2, max_length=200)
    category: str = Field(min_length=2, max_length=100)
    event_date: datetime
    ticket_price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    total_seats: int = Field(gt=0)


class EventUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    venue: str | None = Field(default=None, min_length=2, max_length=200)
    category: str | None = Field(default=None, min_length=2, max_length=100)
    event_date: datetime | None = None
    event_code: str | None = Field(default=None, min_length=2, max_length=50)
    ticket_price: Decimal | None = Field(
        default=None, ge=0, max_digits=10, decimal_places=2
    )
    total_seats: int | None = Field(default=None, gt=0)


class EventResponse(BaseModel):
    id: int
    event_code: str
    name: str
    venue: str
    category: str
    event_date: datetime
    ticket_price: Decimal
    total_seats: int
    available_seats: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AddSeatsRequest(BaseModel):
    seats: int = Field(gt=0)
