"""FastAPI entrypoint for Astro Aacharya."""

import ipaddress
import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles

from backend.app.config import settings
from backend.app.database import init_db
from backend.app.routes import (
    admin,
    assistant,
    auth,
    consultations,
    experts,
    payments,
    reports,
    users,
)

log = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    description="Astro Aacharya Spiritual Intelligence Platform",
    version="1.0.0",
    # Hide docs in production
    docs_url="/api/docs" if settings.debug else None,
    redoc_url="/api/redoc" if settings.debug else None,
    openapi_url="/api/openapi.json" if settings.debug else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Security: skip ngrok browser warning ─────────────────────────────────────
@app.middleware("http")
async def skip_ngrok_warning(request: Request, call_next):
    response = await call_next(request)
    response.headers["ngrok-skip-browser-warning"] = "true"
    return response


# ── Security: block admin portal from non-whitelisted IPs ────────────────────
def _client_ip(request: Request) -> str:
    """Return the real client IP, honouring X-Forwarded-For from Nginx."""
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "0.0.0.0"


def _is_admin_ip_allowed(request: Request) -> bool:
    """Return True if the request comes from an allowed admin IP."""
    allowed_list = settings.admin_ip_list
    if not allowed_list:
        # No whitelist configured — allow all (backward-compatible for local dev)
        return True
    client = _client_ip(request)
    for allowed in allowed_list:
        try:
            if "/" in allowed:
                if ipaddress.ip_address(client) in ipaddress.ip_network(allowed, strict=False):
                    return True
            else:
                if client == allowed:
                    return True
        except ValueError:
            continue
    return False


_ADMIN_BLOCKED_HTML = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Access Denied</title>
<style>
  body{margin:0;display:flex;align-items:center;justify-content:center;
       min-height:100vh;background:#0f0a1a;font-family:sans-serif;color:#fff}
  .box{text-align:center;padding:3rem}
  h1{font-size:4rem;color:#7c3aed;margin:0}
  p{color:#94a3b8;margin-top:1rem}
</style></head>
<body><div class="box">
  <h1>403</h1>
  <h2>Access Denied</h2>
  <p>This portal is restricted. Your IP address has been logged.</p>
</div></body></html>"""

# ── Paths ─────────────────────────────────────────────────────────────────────
ROOT = Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "frontend"
UPLOADS = ROOT / "backend" / "app" / "uploads"
REPORT_STORAGE = ROOT / "backend" / "app" / "reports_storage"

for directory in [
    UPLOADS, UPLOADS / "payments", UPLOADS / "expert",
    UPLOADS / "consultation_payments",
    REPORT_STORAGE / "numerology", REPORT_STORAGE / "astrology",
]:
    directory.mkdir(parents=True, exist_ok=True)

app.mount("/uploads", StaticFiles(directory=str(UPLOADS)), name="uploads")
app.mount("/css", StaticFiles(directory=str(FRONTEND / "css")), name="css")
app.mount("/js", StaticFiles(directory=str(FRONTEND / "js")), name="js")


# ── User Portal ───────────────────────────────────────────────────────────────
@app.get("/user/")
def user_root():
    return FileResponse(FRONTEND / "user" / "login.html")

@app.get("/user/{page_name}")
def user_page(page_name: str):
    page_path = FRONTEND / "user" / f"{page_name}.html"
    if page_path.exists():
        return FileResponse(page_path)
    return FileResponse(FRONTEND / "user" / "login.html")


# ── Expert Portal ─────────────────────────────────────────────────────────────
@app.get("/expert/")
def expert_root():
    return FileResponse(FRONTEND / "expert" / "login.html")

@app.get("/expert/{page_name}")
def expert_page(page_name: str):
    page_path = FRONTEND / "expert" / f"{page_name}.html"
    if page_path.exists():
        return FileResponse(page_path)
    return FileResponse(FRONTEND / "expert" / "login.html")


# ── Admin Portal — IP-restricted ─────────────────────────────────────────────
@app.get("/admin/")
def admin_root(request: Request):
    if not _is_admin_ip_allowed(request):
        log.warning("Admin access blocked for IP: %s", _client_ip(request))
        return HTMLResponse(_ADMIN_BLOCKED_HTML, status_code=403)
    return FileResponse(FRONTEND / "admin" / "login.html")

@app.get("/admin/{page_name}")
def admin_page(page_name: str, request: Request):
    if not _is_admin_ip_allowed(request):
        log.warning("Admin page '%s' blocked for IP: %s", page_name, _client_ip(request))
        return HTMLResponse(_ADMIN_BLOCKED_HTML, status_code=403)
    page_path = FRONTEND / "admin" / f"{page_name}.html"
    if page_path.exists():
        return FileResponse(page_path)
    return FileResponse(FRONTEND / "admin" / "login.html")

# Also block the /api/admin/* routes for non-whitelisted IPs
@app.middleware("http")
async def admin_api_ip_guard(request: Request, call_next):
    if request.url.path.startswith("/api/admin"):
        if not _is_admin_ip_allowed(request):
            log.warning("Admin API blocked for IP: %s path: %s",
                        _client_ip(request), request.url.path)
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "Forbidden"}, status_code=403)
    return await call_next(request)


# ── Pages ─────────────────────────────────────────────────────────────────────
@app.get("/pages/{page_name}")
def generic_page(page_name: str):
    page_path = FRONTEND / "pages" / f"{page_name}.html"
    if page_path.exists():
        return FileResponse(page_path)
    raise HTTPException(status_code=404, detail="Page not found")

@app.get("/pages/")
def pages_root():
    return FileResponse(FRONTEND / "pages" / "order.html")


# ── API routers ───────────────────────────────────────────────────────────────
app.include_router(auth.router,          prefix="/api/auth",          tags=["Auth"])
app.include_router(users.router,         prefix="/api/users",         tags=["Users"])
app.include_router(experts.router,       prefix="/api/experts",       tags=["Experts"])
app.include_router(admin.router,         prefix="/api/admin",         tags=["Admin"])
app.include_router(reports.router,       prefix="/api/reports",       tags=["Reports"])
app.include_router(payments.router,      prefix="/api/payments",      tags=["Payments"])
app.include_router(consultations.router, prefix="/api/consultations", tags=["Consultations"])
app.include_router(assistant.router,     prefix="/api/assistant",     tags=["Assistant"])


@app.on_event("startup")
async def startup_event():
    init_db()
    log.info("Admin IP whitelist: %s",
             settings.admin_ip_list or "OPEN (no whitelist — set ADMIN_ALLOWED_IPS in .env)")


@app.get("/")
def serve_index():
    return FileResponse(FRONTEND / "index.html")

@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}
