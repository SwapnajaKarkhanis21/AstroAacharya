from pathlib import Path
from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Astro Aacharya"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/astro_aacharya"
    upi_id: str = "astroaacharya@upi"
    payment_amount: int = 99
    payment_amount_numerology: int = 99
    payment_amount_astrology: int = 99
    payment_amount_combined: int = 149
    admin_password: str = "astroadmin2026"
    jwt_secret: str = "astro_aacharya_jwt_secret_change_me"
    jwt_algorithm: str = "HS256"
    jwt_expire_hours: int = 12
    upload_root: Path = Path("backend") / "app" / "uploads"
    report_storage_root: Path = Path("backend") / "app" / "reports_storage"
    data_root: Path = Path("datasets")
    supported_languages: tuple[str, ...] = ("en", "hi", "mr")

    # ── Admin IP whitelist ─────────────────────────────────────────────────────
    # Comma-separated list of IPs or CIDR ranges allowed to access /admin/* and
    # /api/admin/*.  Leave empty to allow all IPs (local dev only).
    # Examples:
    #   ADMIN_ALLOWED_IPS=203.0.113.42
    #   ADMIN_ALLOWED_IPS=203.0.113.42,192.168.1.0/24
    # In production always set this to your own static IP or VPN range.
    admin_allowed_ips: str = ""

    @property
    def admin_ip_list(self) -> list:
        """Return parsed list of allowed admin IPs/CIDRs."""
        if not self.admin_allowed_ips.strip():
            return []
        return [x.strip() for x in self.admin_allowed_ips.split(",") if x.strip()]

    @field_validator("admin_allowed_ips", mode="before")
    @classmethod
    def parse_ip_list(cls, v):
        if v is None:
            return ""
        if isinstance(v, (list, tuple)):
            return ",".join(str(x).strip() for x in v if str(x).strip())
        return str(v).strip()

    @field_validator("debug", mode="before")
    @classmethod
    def normalize_debug(cls, value):
        if isinstance(value, str):
            normalized = value.strip().lower()
            if normalized in {"1", "true", "yes", "on", "y"}:
                return True
            if normalized in {"0", "false", "no", "off", "n", "release"}:
                return False
        return value

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }


settings = Settings()
