

from datetime import date, datetime, timezone
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.booking import Booking
from app.models.event import Event
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse
from app.schemas.event import (
    EventCreate,
    EventResponse,
    EventUpdate,
    AddSeatsRequest
)


router = APIRouter(prefix="/api/events", tags=["Events"])


# Admin authorization
def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can perform this action"
        )
    return current_user


# Get upcoming events
@router.get("", response_model=list[EventResponse])
def get_events(db: Session = Depends(get_db)):
    events = (
        db.query(Event)
        .filter(Event.event_date > datetime.now(timezone.utc))
        .order_by(Event.event_date.asc())
        .all()
    )
    return events


# Create event
@router.post(
    "",
    response_model=EventResponse,
    status_code=status.HTTP_201_CREATED
)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    existing_event = db.query(Event).filter(
        Event.event_code == event_data.event_code
    ).first()

    if existing_event:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Event code already exists"
        )

    new_event = Event(
        event_code=event_data.event_code,
        name=event_data.name,
        venue=event_data.venue,
        category=event_data.category,
        event_date=event_data.event_date,
        ticket_price=event_data.ticket_price,
        total_seats=event_data.total_seats,
        available_seats=event_data.total_seats
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# Search and filter events
@router.get("/search", response_model=list[EventResponse])
def search_events(
    name: Optional[str] = None,
    venue: Optional[str] = None,
    category: Optional[str] = None,
    event_date: Optional[date] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Event)

    if name:
        query = query.filter(Event.name.ilike(f"%{name}%"))

    if venue:
        query = query.filter(Event.venue.ilike(f"%{venue}%"))

    if category:
        query = query.filter(Event.category.ilike(f"%{category}%"))

    if event_date:
        query = query.filter(
            Event.event_date >= datetime.combine(
                event_date, datetime.min.time()
            ),
            Event.event_date < datetime.combine(
                event_date, datetime.max.time()
            )
        )

    if start_date:
        query = query.filter(
            Event.event_date >= datetime.combine(
                start_date, datetime.min.time()
            )
        )

    if end_date:
        query = query.filter(
            Event.event_date < datetime.combine(
                end_date, datetime.max.time()
            )
        )

    if min_price is not None:
        query = query.filter(Event.ticket_price >= min_price)

    if max_price is not None:
        query = query.filter(Event.ticket_price <= max_price)

    return query.order_by(Event.event_date.asc()).all()


# Update event
@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    update_data = event_data.model_dump(exclude_unset=True)

    # Prevent duplicate event codes
    if "event_code" in update_data:
        existing_event = (
            db.query(Event)
            .filter(
                Event.event_code == update_data["event_code"],
                Event.id != event_id
            )
            .first()
        )

        if existing_event:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Event code already exists"
            )

    # Prevent total seats from being reduced below booked seats
    if "total_seats" in update_data:
        booked_seats = event.total_seats - event.available_seats
        new_total_seats = update_data["total_seats"]

        if new_total_seats < booked_seats:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Total seats cannot be less than booked seats"
            )
        event.total_seats = new_total_seats
        event.available_seats = new_total_seats - booked_seats

    for key, value in update_data.items():
        if key != "total_seats":
            setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event



# Delete event
@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    # Check whether bookings are associated with this event
    existing_booking = db.query(Booking).filter(
        Booking.event_id == event_id
    ).first()

    if existing_booking:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete this event because bookings are associated with it."
        )

    db.delete(event)
    db.commit()

    return None


# Add seats
@router.post("/{event_id}/add-seats", response_model=EventResponse)
def add_seats(
    event_id: int,
    seats_data: AddSeatsRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .with_for_update()
        .first()
    )

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    event.total_seats += seats_data.seats
    event.available_seats += seats_data.seats

    db.commit()
    db.refresh(event)

    return event


# Book tickets
@router.post(
    "/{event_id}/book",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED
)
def book_tickets(
    event_id: int,
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .with_for_update()
        .first()
    )

    if event is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    if event.event_date <= datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot book tickets for past events"
        )

    if event.available_seats < booking_data.tickets:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough seats available"
        )

    total_price = event.ticket_price * booking_data.tickets
    event.available_seats -= booking_data.tickets

    booking = Booking(
        user_id=current_user.id,
        event_id=event.id,
        tickets=booking_data.tickets,
        total_price=total_price,
        status="confirmed"
    )

    try:
        db.add(booking)
        db.commit()
        db.refresh(booking)
    except Exception:
        db.rollback()
        raise

    return booking
