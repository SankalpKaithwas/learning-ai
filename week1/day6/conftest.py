import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from main import app, get_session
from models import Base


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)

    def override_get_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

# conftest.py is where pytest looks for shared setup, so every test file can use it automatically.
# @pytest.fixture marks setup code. A test receives its result just by naming it as
# a parameter. It's like @BeforeEach that also hands the test an object.
# "sqlite://" with no filename is an "in-memory database". It's thrown away when
# the test ends, so your real products.db isn't touched.
# StaticPool and check_same_thread=False keep one shared connection. The test client runs the
# app in a different thread, and an "in-memory database" exists only on one connection.
# The client fixture runs again for every test, so each test gets a brand-new empty database.
# create_all builds the tables in that fresh database.
# dependency_overrides tells FastAPI to use the test session instead of the real one. It's
# like @MockBean or a @TestConfiguration replacing a bean.
# yield test_client gives the client to the test. The lines after it run as cleanup once
# the test is finished.
# TestClient calls your app directly, with no running server needed.

