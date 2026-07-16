import pytest
from pydantic import ValidationError

from app.schemas import UserCreate


def test_valid_user_schema():
    user = UserCreate(
        username="testuser",
        email="test@example.com",
        password="SecurePass123",
    )

    assert user.username == "testuser"
    assert user.email == "test@example.com"


def test_invalid_email():
    with pytest.raises(ValidationError):
        UserCreate(
            username="testuser",
            email="not-an-email",
            password="SecurePass123",
        )


def test_short_password():
    with pytest.raises(ValidationError):
        UserCreate(
            username="testuser",
            email="test@example.com",
            password="short",
        )
