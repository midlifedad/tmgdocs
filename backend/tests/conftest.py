"""Test configuration and fixtures.

Sets DATABASE_URL to a file-based SQLite before any app imports so that:
1. The app's engine (used by lifespan) resolves to SQLite
2. The test DB override also uses SQLite
Both point to the same file so lifespan create_all and test fixtures work together.
"""

import os

# Must be set BEFORE app imports so get_settings() picks it up on first call
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
os.environ["DEBUG"] = "false"

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.db.session import Base, get_db
from app.main import app


# Test engine using same SQLite file
TEST_DATABASE_URL = "sqlite:///./test.db"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    """Override database dependency with test database session."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    """Create tables before each test, drop after."""
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    """Test client with database dependency override."""
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def pytest_sessionfinish(session, exitstatus):
    """Clean up test database file after test session."""
    test_db = os.path.join(os.getcwd(), "test.db")
    if os.path.exists(test_db):
        os.unlink(test_db)
