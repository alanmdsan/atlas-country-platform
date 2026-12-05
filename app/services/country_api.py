import httpx

from app.core.config import settings

class CountryAPIClient:

    async def get_countries(self):
        countries = []
        offset = 0
        limit = 100
        more = True

        async with httpx.AsyncClient() as client:
            while more:
                response = await client.get(
                    settings.rest_countries_base_url,
                    headers={
                        "Authorization": f"Bearer {settings.rest_countries_api_key}"
                    },
                    params={
                        "limit": limit,
                        "offset": offset,
                    },
                )

                response.raise_for_status()

                data = response.json()["data"]

                countries.extend(data["objects"])

                more = data["meta"]["more"]
                offset += limit

        return countries