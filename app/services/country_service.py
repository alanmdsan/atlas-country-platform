from app.services.country_api import CountryAPIClient
from app.repositories.country_repository import CountryRepository

class CountryService:
    def __init__(self, repository: CountryRepository):
        self.api_client = CountryAPIClient()
        self.repository = repository

    async def sync_countries(self) -> int:
        countries = await self.get_countries()
        self.repository.save_all(countries)
        return len(countries)

    def normalize_country(self, country: dict) -> dict:
        area = country.get("area") or {}
        flag = country.get("flag") or {}

        return {
            "code": country["codes"]["alpha_2"] or None,
            "external_id": country["uuid"],
            "name": country["names"]["common"],
            "official_name": country["names"]["official"],
            "capital": [
                item["name"] for item in country["capitals"]
            ],
            "region": country["region"],
            "subregion": country["subregion"],
            "population": country["population"],
            "area": area.get("kilometers"),
            "flag": flag.get("emoji") or None,
        }

    # list countries from repository
    def list_countries(
        self,
        search: str | None,
        offset: int,
        limit: int,
    ):
        total = self.repository.count(search)
        countries = self.repository.get_all(search, offset, limit)

        return countries, total

    # get countries from api
    async def get_countries(self) -> list[dict]:
        response = await self.api_client.get_countries()

        countries = response["data"]["objects"]

        return [
            self.normalize_country(country)
            for country in countries
        ]