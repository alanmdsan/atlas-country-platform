
import math

from fastapi import APIRouter, Query, Depends
from app.api.dependencies import get_country_service
from app.services.country_service import CountryService
from app.schemas.country import CountryResponse
from app.schemas.pagination import PaginatedResponse

router = APIRouter(
    prefix="/api/v1/countries",
    tags=["Countries"],
)

@router.get("/", response_model=PaginatedResponse[CountryResponse])
async def list_countries(
    service: CountryService = Depends(get_country_service),
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
):
    offset = (page - 1) * limit

    countries, total = service.list_countries(
        search=search,
        offset=offset,
        limit=limit,
    )

    total_pages = math.ceil(total / limit) if total else 0

    return {
        "data": countries,
        "pagination": {
            "total": total,
            "page": page,
            "limit": limit,
            "total_pages": total_pages,
        },
    }
