import uuid

import pytest
from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal
from app.models import User
from app.security import hash_password


def test_create_user_in_database():
    db = SessionLocal()
    unique_value = uuid.uuid4().hex[:10]

    user = User(
        username=f"user_{unique_value}",
        email=f"{unique_value}@example.com",
        password_hash=hash_password("SecurePass123"),
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

        assert user.id is not None
        assert user.password_hash != "SecurePass123"
    finally:
        db.delete(user)
        db.commit()
        db.close()


def test_duplicate_email_is_rejected():
    db = SessionLocal()
    unique_value = uuid.uuid4().hex[:10]
    email = f"{unique_value}@example.com"

    first_user = User(
        username=f"first_{unique_value}",
        email=email,
        password_hash=hash_password("SecurePass123"),
    )

    second_user = User(
        username=f"second_{unique_value}",
        email=email,
        password_hash=hash_password("SecurePass456"),
    )

    try:
        db.add(first_user)
        db.commit()

        db.add(second_user)

        with pytest.raises(IntegrityError):
            db.commit()

        db.rollback()
    finally:
        db.query(User).filter(User.email == email).delete()
        db.commit()
        db.close()
