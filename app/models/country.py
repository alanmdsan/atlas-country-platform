from app.database.base import Base
from decimal import Decimal
from sqlalchemy import String, Integer, BigInteger, Numeric
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    code: Mapped[str | None] = mapped_column(String(2), unique=True)
    external_id: Mapped[str] = mapped_column(String(36), unique=True, nullable=False)

    name: Mapped[str] = mapped_column(String(150), nullable=False)
    official_name: Mapped[str] = mapped_column(String(200), nullable=False)

    capital: Mapped[list[str]] = mapped_column(JSONB, nullable=False)

    region: Mapped[str] = mapped_column(String(100), nullable=False)
    subregion: Mapped[str | None] = mapped_column(String(100), nullable=True)

    population: Mapped[int] = mapped_column(BigInteger, nullable=False)
    area: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)

    flag: Mapped[str | None] = mapped_column(String(10), nullable=True)