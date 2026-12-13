
from sqlalchemy import (
    Column,
    Integer,
    Numeric,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Index
)
from sqlalchemy.sql import func

from app.core.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    event_id = Column(
        Integer,
        ForeignKey("events.id"),
        nullable=False
    )

    tickets = Column(Integer, nullable=False)

    total_price = Column(Numeric(10, 2), nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="confirmed"
    )

    booked_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "tickets >= 1",
            name="check_booking_tickets"
        ),
        CheckConstraint(
            "total_price >= 0",
            name="check_booking_total_price"
        ),
        CheckConstraint(
            "status IN ('confirmed', 'cancelled')",
            name="check_booking_status"
        ),
        Index("ix_bookings_user_id", "user_id"),
        Index("ix_bookings_event_id", "event_id"),
    )
