from collections.abc import AsyncIterator

from sqlalchemy import event
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import DATABASE_URL, DB_ECHO


IS_SQLITE = DATABASE_URL.startswith("sqlite+")

connect_args = {"timeout": 30} if IS_SQLITE else {}

engine = create_async_engine(
    DATABASE_URL,
    echo=DB_ECHO,
    pool_pre_ping=True,
    connect_args=connect_args,
)


if IS_SQLITE:

    @event.listens_for(engine.sync_engine, "connect")
    def configure_sqlite(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()

        try:
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA busy_timeout=30000")
            cursor.execute("PRAGMA synchronous=NORMAL")
        finally:
            cursor.close()


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_db_session() -> AsyncIterator[AsyncSession]:
    async with AsyncSessionLocal() as session:
        yield session


async def initialize_database() -> str:
    if not IS_SQLITE:
        return "not_applicable"

    async with engine.connect() as connection:
        result = await connection.exec_driver_sql(
            "PRAGMA journal_mode=WAL"
        )
        return str(result.scalar_one()).lower()


async def dispose_database() -> None:
    await engine.dispose()
