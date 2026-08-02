from pathlib import Path
from sqlalchemy import Boolean, Date, DateTime, Float, Integer, String, Text, create_engine, inspect, text
from sqlalchemy.orm import sessionmaker, declarative_base
from backend.app.config import settings

engine_kwargs: dict = {}

if settings.database_url.startswith("sqlite"):
    # SQLite — single-file DB, only used for local dev
    engine_kwargs["connect_args"] = {"check_same_thread": False}
else:
    # PostgreSQL — production connection pool
    # pool_size     : persistent connections kept alive (one per worker thread)
    # max_overflow  : burst connections allowed above pool_size
    # pool_timeout  : seconds to wait for a free connection before raising
    # pool_recycle  : recycle connections older than N seconds (avoids stale conn)
    # pool_pre_ping : send a lightweight ping before using a connection;
    #                 drops and replaces any connection the DB has closed
    engine_kwargs["pool_size"]    = 10
    engine_kwargs["max_overflow"] = 20
    engine_kwargs["pool_timeout"] = 30
    engine_kwargs["pool_recycle"] = 1800
    engine_kwargs["pool_pre_ping"] = True

engine = create_engine(settings.database_url, **engine_kwargs)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def _quote_default(value):
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    if isinstance(value, bool):
        return '1' if value else '0'
    return str(value)


def _add_missing_sqlite_columns() -> None:
    inspector = inspect(engine)
    with engine.begin() as conn:
        for table in Base.metadata.sorted_tables:
            if not inspector.has_table(table.name):
                continue
            existing_columns = {col["name"] for col in inspector.get_columns(table.name)}
            for column in table.columns:
                if column.name in existing_columns:
                    continue
                col_type = column.type.compile(engine.dialect)
                default_sql = ""
                if column.default is not None and getattr(column.default, "is_scalar", False):
                    default_sql = f" DEFAULT {_quote_default(column.default.arg)}"
                elif not column.nullable:
                    if isinstance(column.type, (String, Text, Date, DateTime)):
                        default_sql = " DEFAULT ''"
                    elif isinstance(column.type, Boolean):
                        default_sql = " DEFAULT 0"
                    elif isinstance(column.type, (Integer, Float)):
                        default_sql = " DEFAULT 0"
                null_sql = "" if column.nullable else " NOT NULL"
                ddl = f"ALTER TABLE {table.name} ADD COLUMN {column.name} {col_type}{default_sql}{null_sql}"
                conn.execute(text(ddl))


def _is_old_sqlite_schema() -> bool:
    inspector = inspect(engine)
    if not inspector.has_table("users"):
        return False
    columns = {col["name"]: col for col in inspector.get_columns("users")}
    if "hashed_password" in columns and not columns["hashed_password"]["nullable"]:
        return True
    if "email" in columns and not columns["email"]["nullable"]:
        return True
    return False


def _backup_and_reset_sqlite_database() -> None:
    db_path = Path(settings.database_url.replace("sqlite:///", ""))
    if not db_path.exists():
        return
    backup_path = db_path.with_name(f"{db_path.stem}.old{db_path.suffix}")
    original_wal = db_path.with_suffix(db_path.suffix + "-wal")
    original_shm = db_path.with_suffix(db_path.suffix + "-shm")
    engine.dispose()
    db_path.replace(backup_path)
    for path in (original_wal, original_shm):
        if path.exists():
            path.unlink()


def init_db() -> None:
    """Create database tables from model definitions."""
    from backend.app.models import (
        Admin,
        AssistantLog,
        Consultation,
        Expert,
        ExpertNote,
        ExpertUpload,
        Payment,
        Report,
        User,
        NumerologyReport,
        AstrologyReport,
    )

    if settings.database_url.startswith("sqlite") and _is_old_sqlite_schema():
        _backup_and_reset_sqlite_database()

    Base.metadata.create_all(bind=engine)
    if settings.database_url.startswith("sqlite"):
        _add_missing_sqlite_columns()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
