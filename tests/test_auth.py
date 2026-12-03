import pytest

from inventory import auth


def test_password_is_hashed_and_verified(conn):
    auth.create_user(conn, "sena", "secret1", "staff")
    stored = conn.execute("SELECT password_hash FROM users WHERE username='sena'").fetchone()[0]
    assert "secret1" not in stored
    assert auth.authenticate(conn, "sena", "secret1") == {"username": "sena", "role": "staff"}


def test_wrong_password_rejected(conn):  # AC-1
    auth.create_user(conn, "kerem", "secret1", "manager")
    assert auth.authenticate(conn, "kerem", "wrong") is None
    assert auth.authenticate(conn, "nobody", "secret1") is None


def test_invalid_role_and_short_password(conn):
    with pytest.raises(ValueError):
        auth.create_user(conn, "x", "secret1", "boss")
    with pytest.raises(ValueError):
        auth.create_user(conn, "y", "123", "staff")


def test_default_manager_created_once(conn):
    auth.ensure_default_manager(conn)
    auth.ensure_default_manager(conn)
    assert conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 1
