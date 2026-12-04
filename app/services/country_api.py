import httpx

from app.core.config import settings

class CountryAPIClient:

    async def get_countries(self):
        async with httpx.AsyncClient() as client:
            response = await client.get(
                settings.rest_countries_base_url,
                headers={
                    "Authorization": f"Bearer {settings.rest_countries_api_key}"
                },
            )

            response.raise_for_status()

            return response.json()