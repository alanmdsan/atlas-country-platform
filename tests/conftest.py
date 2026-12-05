import pytest

from fastapi.testclient import TestClient
from unittest.mock import Mock

from app.main import app
from app.api.dependencies import get_country_service

@pytest.fixture
def country_service():
    return Mock()


@pytest.fixture
def client(country_service):
    app.dependency_overrides[get_country_service] = lambda: country_service

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()