import databases
from databases import Database
import sqlalchemy as sa
from src.config import settings

database = databases.Database(settings.database_url)
metadata = sa.MetaData()

if settings.environment == "production":
    engine = sa.create_engine(settings.database_url, pool_size=5, max_overflow=10, pool_timeout=30, pool pre ping=True)
else:
    engine = sa.create_engine(settings.database_url, connect_args={"check_same_thread": False}, future=True)