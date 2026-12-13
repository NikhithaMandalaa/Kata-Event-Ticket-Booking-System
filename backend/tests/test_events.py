
from datetime import datetime
from app.models.user import User
from app.models.event import Event
from app.core.security import create_access_token
def test_admin_can_create_event(client, db_session):
    from app.models.user import User
    from app.core.security import create_access_token

    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Admin User",
            "email": "eventadmin@example.com",
            "password": "Admin@12345"
        }
    )
    assert register_response.status_code == 201

    admin_user = db_session.query(User).filter(
        User.email == "eventadmin@example.com"
    ).first()

    admin_user.role = "admin"
    db_session.commit()

    token = create_access_token(admin_user.email)

    response = client.post(
        "/api/events",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "event_code": "EVT001",
            "name": "Python Tech Conference",
            "venue": "Hyderabad Convention Centre",
            "category": "Technology",
            "event_date": "2027-01-15T18:00:00+05:30",
            "ticket_price": 499.00,
            "total_seats": 100
        }
    )

    assert response.status_code == 201

    data = response.json()
    assert data["event_code"] == "EVT001"
    assert data["name"] == "Python Tech Conference"
    assert data["total_seats"] == 100
    assert data["available_seats"] == 100


def test_admin_cannot_create_duplicate_event_code(client, db_session):
    from app.models.user import User
    from app.core.security import create_access_token

    # Register admin
    client.post(
        "/api/auth/register",
        json={
            "name": "Duplicate Admin",
            "email": "duplicateadmin@example.com",
            "password": "Admin@12345"
        }
    )

    admin_user = db_session.query(User).filter(
        User.email == "duplicateadmin@example.com"
    ).first()

    admin_user.role = "admin"
    db_session.commit()

    token = create_access_token(admin_user.email)
    headers = {"Authorization": f"Bearer {token}"}

    event_data = {
        "event_code": "EVT002",
        "name": "Java Developer Conference",
        "venue": "Warangal",
        "category": "Technology",
        "event_date": "2027-02-15T10:00:00+05:30",
        "ticket_price": 300.00,
        "total_seats": 50
    }

    # First event should be created
    first_response = client.post(
        "/api/events",
        headers=headers,
        json=event_data
    )
    assert first_response.status_code == 201

    # Same event code should be rejected
    second_response = client.post(
        "/api/events",
        headers=headers,
        json=event_data
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Event code already exists"


def test_normal_user_cannot_create_event(client):
    # Register a normal user
    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Normal User",
            "email": "normaluser@example.com",
            "password": "User@12345"
        }
    )

    assert register_response.status_code == 201

    # Login as normal user
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "normaluser@example.com",
            "password": "User@12345"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    # Try creating an event
    response = client.post(
        "/api/events",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "event_code": "EVT003",
            "name": "Python Workshop",
            "venue": "Warangal",
            "category": "Technology",
            "event_date": "2027-03-15T10:00:00+05:30",
            "ticket_price": 250.00,
            "total_seats": 40
        }
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Only admins can perform this action"


def test_user_can_view_events(client, db_session):
    from app.models.event import Event

    # Add an event to the test database
    event = Event(
        event_code="EVT004",
        name="Python Developer Meetup",
        venue="Warangal",
        category="Technology",
        event_date="2027-04-15T10:00:00+05:30",
        ticket_price=199.00,
        total_seats=60,
        available_seats=60
    )

    db_session.add(event)
    db_session.commit()

    # Request the event list
    response = client.get("/api/events")

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1
    assert any(
        item["event_code"] == "EVT004"
        for item in data
    )


def test_user_can_search_events_by_category(client, db_session):
    from datetime import datetime
    from app.models.event import Event

    event = Event(
        event_code="EVT005",
        name="Python Advanced Workshop",
        venue="Hyderabad",
        category="Technology",
        event_date=datetime.fromisoformat(
            "2027-05-15T10:00:00+05:30"
        ),
        ticket_price=350.00,
        total_seats=80,
        available_seats=80
    )

    db_session.add(event)
    db_session.commit()

    response = client.get(
        "/api/events/search",
        params={"category": "Technology"}
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1
    assert any(
        item["event_code"] == "EVT005"
        for item in data
    )


def test_admin_can_update_event(client, db_session):
    from datetime import datetime
    from app.models.user import User
    from app.models.event import Event
    from app.core.security import create_access_token, hash_password

    # Create an admin user
    admin = User(
        name="Update Admin",
        email="updateadmin@example.com",
        hashed_password=hash_password("Admin@12345"),
        role="admin"
    )
    db_session.add(admin)

    # Create an event
    event = Event(
        event_code="EVT006",
        name="Old Python Workshop",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat(
            "2027-06-15T10:00:00+05:30"
        ),
        ticket_price=200.00,
        total_seats=50,
        available_seats=50
    )
    db_session.add(event)
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(admin.email)

    # Update the event
    response = client.put(
        f"/api/events/{event.id}",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Updated Python Workshop",
            "venue": "Hyderabad",
            "ticket_price": 350.00
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Updated Python Workshop"
    assert data["venue"] == "Hyderabad"
    assert float(data["ticket_price"]) == 350.00


def test_admin_can_delete_event(client, db_session):
    from datetime import datetime
    from app.models.user import User
    from app.models.event import Event
    from app.core.security import create_access_token, hash_password

    # Create admin
    admin = User(
        name="Delete Admin",
        email="deleteadmin@example.com",
        hashed_password=hash_password("Admin@12345"),
        role="admin"
    )
    db_session.add(admin)

    # Create event
    event = Event(
        event_code="EVT007",
        name="Old Technology Meetup",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat(
            "2027-07-15T10:00:00+05:30"
        ),
        ticket_price=250.00,
        total_seats=50,
        available_seats=50
    )
    db_session.add(event)
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(admin.email)

    # Delete event
    response = client.delete(
        f"/api/events/{event.id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 204

    # Verify event is deleted
    deleted_event = db_session.query(Event).filter(
        Event.id == event.id
    ).first()

    assert deleted_event is None


def test_admin_can_add_seats_to_event(client, db_session):
    from datetime import datetime
    from app.models.user import User
    from app.models.event import Event
    from app.core.security import create_access_token, hash_password

    # Create admin
    admin = User(
        name="Seat Admin",
        email="seatadmin@example.com",
        hashed_password=hash_password("Admin@12345"),
        role="admin"
    )
    db_session.add(admin)

    # Create event
    event = Event(
        event_code="EVT008",
        name="Python Workshop",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat(
            "2027-08-15T10:00:00+05:30"
        ),
        ticket_price=300.00,
        total_seats=50,
        available_seats=40
    )
    db_session.add(event)
    db_session.commit()
    db_session.refresh(event)

    token = create_access_token(admin.email)

    # Add 20 seats
    response = client.post(
        f"/api/events/{event.id}/add-seats",
        headers={"Authorization": f"Bearer {token}"},
        json={"seats": 20}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["total_seats"] == 70
    assert data["available_seats"] == 60


def test_user_can_search_events_by_venue(client, db_session):
    user = User(
        name="Venue Search User",
        email="venue_search@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="VENUE001",
        name="Tech Conference",
        venue="Hyderabad",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, event])
    db_session.commit()

    token = create_access_token(user.email)

    response = client.get(
        "/api/events/search?venue=Hyderabad",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) >= 1
    assert any(item["venue"] == "Hyderabad" for item in response.json())


def test_user_can_search_events_by_price_range(client, db_session):
    user = User(
        name="Price Search User",
        email="price_search@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="PRICE001",
        name="Affordable Tech Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, event])
    db_session.commit()

    token = create_access_token(user.email)

    response = client.get(
        "/api/events/search?min_price=400&max_price=600",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert any(item["event_code"] == "PRICE001" for item in response.json())


def test_user_can_search_events_by_date_range(client, db_session):
    user = User(
        name="Date Search User",
        email="date_search@example.com",
        hashed_password="test_password",
        role="user"
    )

    event = Event(
        event_code="DATE001",
        name="Date Range Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, event])
    db_session.commit()

    token = create_access_token(user.email)

    response = client.get(
        "/api/events/search?start_date=2027-08-01&end_date=2027-08-31",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert any(
        item["event_code"] == "DATE001"
        for item in response.json()
    )


def test_event_list_shows_only_upcoming_events(client, db_session):
    user = User(
        name="Upcoming User",
        email="upcoming@example.com",
        hashed_password="test_password",
        role="user"
    )

    upcoming_event = Event(
        event_code="UPCOMING001",
        name="Upcoming Conference",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    past_event = Event(
        event_code="PAST001",
        name="Past Conference",
        venue="Hyderabad",
        category="Technology",
        event_date=datetime.fromisoformat("2025-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    db_session.add_all([user, upcoming_event, past_event])
    db_session.commit()

    token = create_access_token(user.email)

    response = client.get(
        "/api/events",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200

    event_codes = [item["event_code"] for item in response.json()]

    assert "UPCOMING001" in event_codes
    assert "PAST001" not in event_codes


def test_admin_cannot_update_event_with_duplicate_code(client, db_session):
    admin = User(
        name="Update Admin",
        email="update_admin@example.com",
        hashed_password="test_password",
        role="admin"
    )

    event_one = Event(
        event_code="UPDATE001",
        name="First Event",
        venue="Warangal",
        category="Technology",
        event_date=datetime.fromisoformat("2027-08-15T10:00:00+05:30"),
        ticket_price=500.00,
        total_seats=50,
        available_seats=50
    )

    event_two = Event(
        event_code="UPDATE002",
        name="Second Event",
        venue="Hyderabad",
        category="Technology",
        event_date=datetime.fromisoformat("2027-09-15T10:00:00+05:30"),
        ticket_price=600.00,
        total_seats=60,
        available_seats=60
    )

    db_session.add_all([admin, event_one, event_two])
    db_session.commit()
    db_session.refresh(admin)
    db_session.refresh(event_two)

    token = create_access_token(admin.email)

    response = client.put(
        f"/api/events/{event_two.id}",
        json={"event_code": "UPDATE001"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 409
