def test_health_check(client):
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": "Atlas",
    }


def test_list_countries(client, country_service):
    country = {
        "code": "BR",
        "external_id": "123",
        "name": "Brazil",
        "official_name": "Federative Republic of Brazil",
        "capital": ["Brasilia"],
        "region": "Americas",
        "subregion": "South America",
        "population": 203000000,
        "area": 8510000.0,
        "flag": "🇧🇷",
    }

    country_service.list_countries.return_value = ([country], 25)

    response = client.get("/api/v1/countries/")

    assert response.status_code == 200

    data = response.json()

    assert len(data["data"]) == 1
    assert data["data"][0]["name"] == "Brazil"

    assert data["pagination"] == {
        "total": 25,
        "page": 1,
        "limit": 10,
        "total_pages": 3,
    }


def test_list_countries_pagination(client, country_service):
    country_service.list_countries.return_value = ([], 25)

    response = client.get(
        "/api/v1/countries/?search=bra&page=2&limit=5"
    )

    assert response.status_code == 200

    country_service.list_countries.assert_called_once_with(
        search="bra",
        offset=5,
        limit=5,
    )