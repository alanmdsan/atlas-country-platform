from app.services.country_api import CountryAPIClient

class CountryService:

    def __init__(self):
        self.api_client = CountryAPIClient()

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

    async def get_countries(self) -> list[dict]:
        response = await self.api_client.get_countries()

        countries = response["data"]["objects"]

        return [
            self.normalize_country(country)
            for country in countries
        ]