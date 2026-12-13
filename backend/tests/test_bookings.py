
from datetime import datetime
from app.models.user import User
from app.models.event import Event
from app.core.security import create_access_token
from app.models.booking import Booking


def test_user_can_book_tickets(client, db_session):
    # Create a normal user
    user = User(
        name="Booking User",
        email="bookinguser@example.com",
        hashed_password="test_hashed_password",
        role="user"
    )
    db_session.add(user)

    # Create an event
    event = Event(
        event_code="BOOK001",
        name="Python Conference",
        venue="Hyderabad",
        category="Technology",
        event_date=datetime.fromisoformat(
            "2027-08-15T10:00:00+05:30"
        ),
        ticket_price=500.00,
        total_seats=100,
        available_seats=100
    )
    db_session.add(event)
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(user.email)

    # Book 2 tickets
    response = client.post(
        f"/api/events/{event.id}/book",
        headers={"Authorization": f"Bearer {token}"},
        json={"tickets": 2}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["tickets"] == 2
    assert float(data["total_price"]) == 1000.00
    assert data["status"] == "confirmed"

    # Verify available seats decreased
    db_session.refresh(event)
    assert event.available_seats == 98

def test_booking_more_tickets_than_available(client, db_session):
    user = User(
        name="Limit User",
        email="limituser@example.com",
        hashed_password="test_password",
        role="user"
    )
    event = Event(
        event_code="BOOK002",
        name="Limited Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=5,
        available_seats=2
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/events/{event.id}/book",
        headers={"Authorization": f"Bearer {token}"},
        json={"tickets": 3}
    )

    assert response.status_code == 400

    db_session.refresh(event)
    assert event.available_seats == 2


def test_cannot_book_past_event(client, db_session):
    user = User(
        name="Past User",
        email="pastuser@example.com",
        hashed_password="test_password",
        role="user"
    )
    event = Event(
        event_code="BOOK003",
        name="Past Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2025-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/events/{event.id}/book",
        headers={"Authorization": f"Bearer {token}"},
        json={"tickets": 2}
    )

    assert response.status_code == 400

    db_session.refresh(event)
    assert event.available_seats == 50


def test_cannot_book_zero_tickets(client, db_session):
    user = User(
        name="Zero User",
        email="zerouser@example.com",
        hashed_password="test_password",
        role="user"
    )
    event = Event(
        event_code="BOOK004",
        name="Zero Test Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/events/{event.id}/book",
        headers={"Authorization": f"Bearer {token}"},
        json={"tickets": 0}
    )

    assert response.status_code == 422

    db_session.refresh(event)
    assert event.available_seats == 50

def test_user_can_view_own_bookings(client, db_session):
    user = User(
        name="My Booking User",
        email="mybooking@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="BOOK005",
        name="My Booking Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=48
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(user)
    db_session.refresh(event)

    booking = Booking(
        user_id=user.id,
        event_id=event.id,
        tickets=2,
        total_price=1000.00,
        status="confirmed"
    )

    db_session.add(booking)
    db_session.commit()

    token = create_access_token(user.email)

    response = client.get(
        "/api/bookings/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["tickets"] == 2
    assert float(response.json()[0]["total_price"]) == 1000.00


def test_user_can_cancel_own_booking(client, db_session):
    user = User(
        name="Cancel User",
        email="canceluser@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="BOOK006",
        name="Cancellation Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=48
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(user)
    db_session.refresh(event)

    booking = Booking(
        user_id=user.id,
        event_id=event.id,
        tickets=2,
        total_price=1000.00,
        status="confirmed"
    )

    db_session.add(booking)
    db_session.commit()
    db_session.refresh(booking)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"

    db_session.refresh(event)
    assert event.available_seats == 50


def test_user_cannot_cancel_booking_twice(client, db_session):
    user = User(
        name="Double Cancel User",
        email="doublecancel@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="BOOK007",
        name="Double Cancellation Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=48
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(user)
    db_session.refresh(event)

    booking = Booking(
        user_id=user.id,
        event_id=event.id,
        tickets=2,
        total_price=1000.00,
        status="cancelled"
    )

    db_session.add(booking)
    db_session.commit()
    db_session.refresh(booking)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 400

    db_session.refresh(event)
    assert event.available_seats == 48


def test_user_cannot_cancel_another_users_booking(client, db_session):
    owner = User(
        name="Booking Owner",
        email="owner@example.com",
        hashed_password="test_password",
        role="user"
    )
    another_user = User(
        name="Another User",
        email="another@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="BOOK008",
        name="Ownership Test Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=48
    )

    db_session.add_all([owner, another_user, event])
    db_session.commit()
    db_session.refresh(owner)
    db_session.refresh(another_user)
    db_session.refresh(event)

    booking = Booking(
        user_id=owner.id,
        event_id=event.id,
        tickets=2,
        total_price=1000.00,
        status="confirmed"
    )

    db_session.add(booking)
    db_session.commit()
    db_session.refresh(booking)

    token = create_access_token(another_user.email)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403

    db_session.refresh(booking)
    db_session.refresh(event)

    assert booking.status == "confirmed"
    assert event.available_seats == 48


def test_user_cannot_cancel_after_event_starts(client, db_session):
    user = User(
        name="Past Event User",
        email="pastevent@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="BOOK009",
        name="Past Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2025-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=48
    )

    db_session.add_all([user, event])
    db_session.commit()
    db_session.refresh(user)
    db_session.refresh(event)

    booking = Booking(
        user_id=user.id,
        event_id=event.id,
        tickets=2,
        total_price=1000.00,
        status="confirmed"
    )

    db_session.add(booking)
    db_session.commit()
    db_session.refresh(booking)

    token = create_access_token(user.email)

    response = client.post(
        f"/api/bookings/{booking.id}/cancel",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 400

    db_session.refresh(booking)
    db_session.refresh(event)

    assert booking.status == "confirmed"
    assert event.available_seats == 48
