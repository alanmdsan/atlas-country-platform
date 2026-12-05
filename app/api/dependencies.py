from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.repositories.country_repository import CountryRepository
from app.services.country_service import CountryService

def get_country_service(
    db: Session = Depends(get_db),
) -> CountryService:
    repository = CountryRepository(db)
    return CountryService(repository)