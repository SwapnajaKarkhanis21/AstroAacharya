"""Shared utilities."""

import json
import random
import string
from datetime import date


def generate_report_code() -> str:
    """Unique 10-char alphanumeric report code."""
    chars = string.ascii_uppercase + string.digits
    return "AA" + "".join(random.choices(chars, k=8))


def safe_filename(name: str) -> str:
    """Filesystem-safe name fragment."""
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name.strip())[:50]


def serialize_report_data(data: dict) -> str:
    """JSON for DB storage with date handling."""

    def default(obj):
        if isinstance(obj, date):
            return obj.isoformat()
        raise TypeError

    return json.dumps(data, default=default)


def deserialize_report_data(raw: str) -> dict:
    if not raw:
        return {}
    return json.loads(raw)
