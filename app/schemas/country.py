from pydantic import BaseModel, ConfigDict

class CountryResponse(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        from_attributes=True,
    )

    code: str | None
    external_id: str
    name: str
    official_name: str
    capital: list[str]
    region: str
    subregion: str | None
    population: int
    area: float | None
    flag: str | None