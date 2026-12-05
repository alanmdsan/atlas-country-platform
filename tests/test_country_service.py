
import asyncio
from unittest.mock import AsyncMock, Mock
from app.services.country_service import CountryService

def test_normalize_country():
    service = CountryService(repository=None)

    country = {
        "uuid": "123",
        "codes": {"alpha_2": "BR"},
        "names": {
            "common": "Brazil",
            "official": "Federative Republic of Brazil",
        },
        "capitals": [{"name": "Brasilia"}],
        "region": "Americas",
        "subregion": "South America",
        "population": 203000000,
        "area": {"kilometers": 8510000},
        "flag": {"emoji": "🇧🇷"},
    }

    result = service.normalize_country(country)

    assert result["external_id"] == "123"
    assert result["code"] == "BR"
    assert result["name"] == "Brazil"
    assert result["capital"] == ["Brasilia"]
    assert result["population"] == 203000000
    assert result["area"] == 8510000
    assert result["flag"] == "🇧🇷"


def test_sync_countries():
    repository = Mock()
    service = CountryService(repository)

    countries = [
        {"name": "Brazil"},
        {"name": "Portugal"},
    ]

    service.get_countries = AsyncMock(return_value=countries)

    result = asyncio.run(service.sync_countries())

    assert result == 2
    repository.save_all.assert_called_once_with(countries)


def test_sync_empty_countries():
    repository = Mock()
    service = CountryService(repository)

    service.get_countries = AsyncMock(return_value=[])

    result = asyncio.run(service.sync_countries())

    assert result == 0
    repository.save_all.assert_called_once_with([])
