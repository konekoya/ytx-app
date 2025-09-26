from .database import engine, Base
from ..models.job import DownloadJob  # This import is crucial!


def create_tables():
    """Create all tables"""
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created!")


def init_db():
    """Initialize database"""
    create_tables()
    print("Database tables created successfully!")
