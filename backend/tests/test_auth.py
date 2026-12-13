
from app.core.security import create_access_token

def test_register_user(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "testuser@example.com"
    assert "hashed_password" not in response.json()


def test_register_duplicate_email(client):
    user_data = {
        "name": "Test User",
        "email": "duplicate@example.com",
        "password": "Test@12345"
    }

    first_response = client.post(
        "/api/auth/register",
        json=user_data
    )

    second_response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_register_invalid_email(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "invalid-email",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 422


def test_register_short_password(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "short@example.com",
            "password": "123"
        }
    )

    assert response.status_code == 422


def test_login_user(client):
    client.post(
        "/api/auth/register",
        json={
            "name": "Login User",
            "email": "login@example.com",
            "password": "Login@12345"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@example.com",
            "password": "Login@12345"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={
            "name": "Login User",
            "email": "wrongpass@example.com",
            "password": "Login@12345"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "wrongpass@example.com",
            "password": "Wrong@12345"
        }
    )

    assert response.status_code == 401


def test_login_unregistered_user(client):
    response = client.post(
        "/api/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "Unknown@12345"
        }
    )

    assert response.status_code == 401

def test_invalid_token(client):
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


def test_missing_token(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_get_current_user_profile(client):
    # Register a user
    client.post(
        "/api/auth/register",
        json={
            "name": "Profile User",
            "email": "profile@example.com",
            "password": "Profile@123"
        }
    )

    # Login and receive JWT token
    login_response = client.post(
        "/api/auth/login",
        json={
            "email": "profile@example.com",
            "password": "Profile@123"
        }
    )

    token = login_response.json()["access_token"]

    # Access protected profile
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "profile@example.com"
    assert response.json()["name"] == "Profile User"
    assert "hashed_password" not in response.json()


def test_admin_user_can_be_created(db_session):
    from app.models.user import User
    from app.core.security import hash_password

    admin = User(
        name="Admin User",
        email="admin@example.com",
        hashed_password=hash_password("Admin@12345"),
        role="admin"
    )

    db_session.add(admin)
    db_session.commit()

    saved_admin = db_session.query(User).filter(
        User.email == "admin@example.com"
    ).first()

    assert saved_admin is not None
    assert saved_admin.role == "admin"
