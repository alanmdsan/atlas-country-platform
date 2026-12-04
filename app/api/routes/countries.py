
import math

from fastapi import APIRouter, Query
from app.schemas.country import CountryResponse
from app.schemas.pagination import PaginatedResponse

router = APIRouter(
    prefix="/api/v1/countries",
    tags=["Countries"],
)


@router.get("/", response_model=PaginatedResponse[CountryResponse])
async def list_countries(
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
):
    total = 250
    offset = (page - 1) * limit
    total_pages = math.ceil(total / limit)

    return {
        "data": [
            {
                "code": "BR",
                "name": "Brazil",
                "official_name": "Federative Republic of Brazil",
                "capital": ["Brasília"],
                "region": "Americas",
                "subregion": "South America",
                "population": 212000000,
                "area": 8515767.0,
                "flag": "🇧🇷",
            }
        ],
        "pagination": {
            "total": total,
            "page": page,
            "limit": limit,
            "total_pages": total_pages,
        },
    }
