"""User authentication and roles (WBS 1.3.1, board item: User Authentication).

Passwords are stored only as salted PBKDF2 hashes.
"""
import hashlib
import hmac
import os

ROLES = ("manager", "staff")
_ITERATIONS = 120_000


def hash_password(password: str, salt: bytes = None) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, _ITERATIONS)
    return salt.hex() + "$" + digest.hex()


def verify_password(password: str, stored: str) -> bool:
    salt_hex, digest_hex = stored.split("$")
    check = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex), _ITERATIONS)
    return hmac.compare_digest(check.hex(), digest_hex)


def create_user(conn, username: str, password: str, role: str = "staff") -> None:
    if role not in ROLES:
        raise ValueError(f"Unknown role: {role}")
    if len(password) < 6:
        raise ValueError("Password must have at least 6 characters")
    conn.execute("INSERT INTO users(username, password_hash, role) VALUES (?, ?, ?)",
                 (username.strip(), hash_password(password), role))
    conn.commit()


def authenticate(conn, username: str, password: str):
    """Return {'username', 'role'} if the credentials are valid, otherwise None."""
    row = conn.execute("SELECT username, password_hash, role FROM users WHERE username = ?",
                       (username.strip(),)).fetchone()
    if row and verify_password(password, row["password_hash"]):
        return {"username": row["username"], "role": row["role"]}
    return None


def ensure_default_manager(conn) -> None:
    """Create a first manager account (admin / aras2026) when the database is empty."""
    if conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        create_user(conn, "admin", "aras2026", "manager")
