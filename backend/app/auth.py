"""
Auth utilities — JWT tokens and password hashing.
Uses only stdlib + PyJWT + passlib (already common deps).
Falls back to simple hash if passlib not installed.
"""

import hashlib
import hmac
import json
import base64
import time
from datetime import datetime, timedelta
from typing import Optional

from backend.app.config import settings


# ── Password hashing (simple SHA-256 + salt, no extra deps) ──────────────────

def hash_password(password: str) -> str:
    """Return salted SHA-256 hash of password."""
    salt = "astro_aacharya_salt_2026"
    return hashlib.sha256(f"{salt}{password}{salt}".encode()).hexdigest()


def verify_password(plain: str, hashed: str) -> bool:
    return hmac.compare_digest(hash_password(plain), hashed)


# ── JWT (manual implementation — no extra deps) ───────────────────────────────

def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _b64url_decode(s: str) -> bytes:
    padding = 4 - len(s) % 4
    if padding != 4:
        s += "=" * padding
    return base64.urlsafe_b64decode(s)


def create_token(payload: dict, expire_hours: int = None) -> str:
    """Create a signed JWT token."""
    hours = expire_hours or settings.jwt_expire_hours
    header = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode())
    exp = int(time.time()) + hours * 3600
    claims = {**payload, "exp": exp, "iat": int(time.time())}
    body = _b64url_encode(json.dumps(claims).encode())
    sig_input = f"{header}.{body}".encode()
    sig = hmac.new(settings.jwt_secret.encode(), sig_input, hashlib.sha256).digest()
    return f"{header}.{body}.{_b64url_encode(sig)}"


def decode_token(token: str) -> Optional[dict]:
    """Decode and verify JWT. Returns payload or None if invalid/expired."""
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return None
        header, body, sig = parts
        sig_input = f"{header}.{body}".encode()
        expected = hmac.new(settings.jwt_secret.encode(), sig_input, hashlib.sha256).digest()
        if not hmac.compare_digest(_b64url_decode(sig), expected):
            return None
        claims = json.loads(_b64url_decode(body))
        if claims.get("exp", 0) < int(time.time()):
            return None
        return claims
    except Exception:
        return None
