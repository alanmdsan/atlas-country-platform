import asyncio
import typer

from app.database.connection import SessionLocal
from app.repositories.country_repository import CountryRepository
from app.services.country_service import CountryService

app = typer.Typer(
    no_args_is_help=True,
)

@app.callback()
def main():
    """Atlas Country Platform CLI."""

@app.command()
def sync_countries():
    asyncio.run(run_sync())

async def run_sync():
    db = SessionLocal()

    try:
        repository = CountryRepository(db)
        service = CountryService(repository)

        total = await service.sync_countries()

        print(f"{total} countries synchronized successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    app()