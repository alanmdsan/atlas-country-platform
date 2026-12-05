
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from sqlalchemy.dialects.postgresql import insert

from app.models.country import Country

class CountryRepository:
    def __init__(self, db: Session):
        self.db = db

    def save_all(self, countries: list[dict]) -> None:
        if not countries:
            return

        statement = insert(Country).values(countries)

        statement = statement.on_conflict_do_update(
            index_elements=[Country.external_id],
            set_={
                "code": statement.excluded.code,
                "name": statement.excluded.name,
                "official_name": statement.excluded.official_name,
                "capital": statement.excluded.capital,
                "region": statement.excluded.region,
                "subregion": statement.excluded.subregion,
                "population": statement.excluded.population,
                "area": statement.excluded.area,
                "flag": statement.excluded.flag,
            },
        )

        try:
            self.db.execute(statement)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
    
    def count(self, search: str | None = None) -> int:
        statement = select(func.count()).select_from(Country)

        if search:
            statement = statement.where(
                Country.name.ilike(f"%{search}%")
            )

        return self.db.scalar(statement)

    def get_all(
        self,
        search: str | None = None,
        offset: int = 0,
        limit: int = 10,
    ) -> list[Country]:
        statement = select(Country)

        if search:
            statement = statement.where(
                Country.name.ilike(f"%{search}%")
            )
        
        statement = (
            statement
            .order_by(Country.name)
            .offset(offset)
            .limit(limit)
        )

        return self.db.scalars(statement).all()
